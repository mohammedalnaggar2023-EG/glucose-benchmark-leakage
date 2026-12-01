"""Forecasters with one interface: fit(train_series) then predict(series, origins, H, scenario) -> (n, H, Q).

Every model returns quantiles at QS so that intervals, conformal calibration and hypoglycemia
probabilities are computed identically for all models.
"""
from __future__ import annotations

import tempfile
import time
import warnings

import numpy as np
from scipy.stats import norm

from .data import SCENARIOS, PatientSeries

QS = np.array([0.025, 0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95, 0.975])


def ffill(a: np.ndarray) -> np.ndarray:
    a = a.copy()
    if np.isnan(a[0]):
        first = np.flatnonzero(~np.isnan(a))
        a[0] = a[first[0]] if len(first) else 120.0
    for i in range(1, len(a)):
        if np.isnan(a[i]):
            a[i] = a[i - 1]
    return a


def valid_origins(ps: PatientSeries, rng: slice, ctx: int, H: int, stride: int = 1,
                  require_real: bool = True) -> np.ndarray:
    lo = max(rng.start or 0, ctx)
    hi = min(rng.stop, len(ps.y) - H)
    idx = np.arange(lo, hi)
    keep = ~np.isnan(ps.y[idx])
    if require_real:
        keep &= ps.is_real[idx]
    idx = idx[keep]
    return idx[::stride]


class Forecaster:
    name = "base"
    needs_fit = False

    def fit(self, train: list[tuple[PatientSeries, slice]], H: int, scenario: str):
        return self

    def predict(self, ps: PatientSeries, origins: np.ndarray, H: int, scenario: str) -> np.ndarray:
        raise NotImplementedError


# ------------------------------------------------------------------ baselines
class Persistence(Forecaster):
    """Last value + empirical h-step change quantiles (learned on the training split)."""
    name = "persistence"
    needs_fit = True

    def fit(self, train, H, scenario):
        deltas = [[] for _ in range(H)]
        for ps, sl in train:
            y = ps.y[sl]
            for h in range(1, H + 1):
                d = y[h:] - y[:-h]
                deltas[h - 1].append(d[~np.isnan(d)])
        self.q = np.stack([np.quantile(np.concatenate(d), QS) for d in deltas])  # (H, Q)
        return self

    def predict(self, ps, origins, H, scenario):
        last = ps.y[origins][:, None, None]
        return last + self.q[None]


class ARIMA(Forecaster):
    """Local ARIMA(2,1,1) per patient; Gaussian predictive quantiles."""
    name = "arima"
    needs_fit = False

    def predict(self, ps, origins, H, scenario, ctx=96):
        from statsmodels.tsa.arima.model import ARIMA as SMARIMA
        y = ffill(ps.y)
        n_train = max(int(origins.min()) if len(origins) else 0, ctx)
        lo = max(0, n_train - int(30 * 1440 / ps.step_min))  # fit on at most the last 30 days
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            res = SMARIMA(y[lo:n_train], order=(2, 1, 1)).fit()
        out = np.empty((len(origins), H, len(QS)))
        z = norm.ppf(QS)
        for k, i in enumerate(origins):
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                r = res.apply(y[max(0, i + 1 - 4 * ctx): i + 1])
                f = r.get_forecast(H)
            mu, se = f.predicted_mean, np.sqrt(f.var_pred_mean)
            out[k] = mu[:, None] + se[:, None] * z[None]
        return out


class LGBMQuantile(Forecaster):
    """Global LightGBM quantile regression, direct multi-horizon, covariate-aware."""
    name = "lgbm"
    needs_fit = True

    GRID = [dict(num_leaves=15, learning_rate=0.05, n_estimators=300),
            dict(num_leaves=31, learning_rate=0.05, n_estimators=300),
            dict(num_leaves=31, learning_rate=0.03, n_estimators=500),
            dict(num_leaves=63, learning_rate=0.05, n_estimators=300)]

    MONO_SIGN = {"carbs": 1, "cob": 1, "bolus": -1, "iob": -1}

    def __init__(self, lags: int = 12, n_estimators: int = 300, tune: bool = False, fit_stride: int = 2,
                 monotone: bool = False, point: bool = False):
        self.lags, self.n_estimators, self.tune, self.fit_stride = lags, n_estimators, tune, fit_stride
        # LightGBM forbids monotone constraints with the quantile objective, so the constrained model is a
        # squared-error (mean) model whose quantiles are added from held-out residuals ("point" mode).
        self.monotone, self.point = monotone, point or monotone
        self.params = dict(num_leaves=31, learning_rate=0.05, n_estimators=n_estimators)
        if monotone:
            self.name = "lgbm_mono"
        elif self.point:
            self.name = "lgbm_l2"

    def _mono(self, scenario):
        """Physiological sign constraints on the forecast change: carbohydrate/COB raise it, insulin/IOB lower it."""
        if not self.monotone:
            return {}
        sc = SCENARIOS[scenario]
        cons = [0] * (self.lags + 2) + [self.MONO_SIGN.get(c, 0) for c in sc["past"]] \
            + [self.MONO_SIGN.get(c, 0) for c in sc["future"]]
        return dict(monotone_constraints=cons, monotone_constraints_method="advanced")

    def _features(self, ps, origins, H, scenario):
        sc = SCENARIOS[scenario]
        y = ffill(ps.y)
        X = [np.stack([y[origins - l] for l in range(self.lags)], 1)]
        X.append((y[origins] - y[origins - 1])[:, None])
        X.append((y[origins] - y[origins - 3])[:, None])
        for c in sc["past"]:
            X.append(ps.cov[c][origins][:, None])
        for c in sc["future"]:
            fut = np.stack([ps.cov[c][origins + h] for h in range(1, H + 1)], 1)
            if c in ("carbs", "bolus") and not sc.get("next_only", False):
                X.append(fut.sum(1, keepdims=True))
            else:
                X.append(fut[:, [0]])
        return np.hstack(X)

    def _xy(self, train, H, scenario):
        Xs, Ys = [], []
        for ps, sl in train:
            o = valid_origins(ps, sl, self.lags + 3, H, self.fit_stride)
            if len(o) == 0:
                continue
            Xs.append(self._features(ps, o, H, scenario))
            Ys.append(np.stack([ps.y[o + h] - ps.y[o] for h in range(1, H + 1)], 1))
        return np.vstack(Xs), np.vstack(Ys)

    @staticmethod
    def fitted_steps(H):
        """Horizon steps that get their own models (15-min grid: 15-60 min and 120 min); others interpolated."""
        return sorted(set(range(min(H, 4))) | {H - 1})

    def _split_inner(self, train):
        inner_tr, inner_va = [], []
        for ps, sl in train:
            cut = sl.start + int(0.8 * (sl.stop - sl.start))
            inner_tr.append((ps, slice(sl.start, cut)))
            inner_va.append((ps, slice(cut, sl.stop)))
        return inner_tr, inner_va

    def _fit_point(self, train, H, scenario):
        """Mean model (optionally monotone) + empirical residual quantiles from an inner hold-out."""
        import lightgbm as lgb
        mk = lambda g: lgb.LGBMRegressor(objective="regression", min_child_samples=20, verbose=-1,
                                         **g, **self._mono(scenario))
        inner_tr, inner_va = self._split_inner(train)
        Xt, Yt = self._xy(inner_tr, H, scenario)
        Xv, Yv = self._xy(inner_va, H, scenario)
        grid = self.GRID if self.tune else [self.params]
        h = H - 1
        mt, mv = ~np.isnan(Yt[:, h]), ~np.isnan(Yv[:, h])
        best, best_loss = grid[0], np.inf
        for g in grid:
            r = Yv[mv, h] - mk(g).fit(Xt[mt], Yt[mt, h]).predict(Xv[mv])
            if np.mean(r ** 2) < best_loss:
                best, best_loss = g, np.mean(r ** 2)
        self.params = best
        self.offsets = {}
        for hh in self.fitted_steps(H):
            mt, mv = ~np.isnan(Yt[:, hh]), ~np.isnan(Yv[:, hh])
            r = Yv[mv, hh] - mk(best).fit(Xt[mt], Yt[mt, hh]).predict(Xv[mv])
            self.offsets[hh] = np.quantile(r, QS)
        X, Y = self._xy(train, H, scenario)
        self.models, self.H = {}, H
        for hh in self.fitted_steps(H):
            m = ~np.isnan(Y[:, hh])
            self.models[(hh, -1)] = mk(best).fit(X[m], Y[m, hh])
        return self

    def fit(self, train, H, scenario):
        import lightgbm as lgb
        if self.point:
            return self._fit_point(train, H, scenario)
        if self.tune:
            # equal-budget tuning: last 20% of every training segment is an inner validation set,
            # scored by mean pinball loss of the 0.1/0.5/0.9 quantiles at the last horizon step
            inner_tr, inner_va = [], []
            for ps, sl in train:
                cut = sl.start + int(0.8 * (sl.stop - sl.start))
                inner_tr.append((ps, slice(sl.start, cut)))
                inner_va.append((ps, slice(cut, sl.stop)))
            Xt, Yt = self._xy(inner_tr, H, scenario)
            Xv, Yv = self._xy(inner_va, H, scenario)
            h = H - 1
            mt, mv = ~np.isnan(Yt[:, h]), ~np.isnan(Yv[:, h])
            best, best_loss = None, np.inf
            for g in self.GRID:
                loss = 0.0
                for q in (0.1, 0.5, 0.9):
                    m = lgb.LGBMRegressor(objective="quantile", alpha=q, min_child_samples=20, verbose=-1,
                                          **g, **self._mono(scenario))
                    m.fit(Xt[mt], Yt[mt, h])
                    r = Yv[mv, h] - m.predict(Xv[mv])
                    loss += np.mean(np.maximum(q * r, (q - 1) * r))
                if loss < best_loss:
                    best, best_loss = g, loss
            self.params = best
        X, Y = self._xy(train, H, scenario)
        self.models = {}
        self.H = H
        for h in self.fitted_steps(H):
            m = ~np.isnan(Y[:, h])
            for qi, q in enumerate(QS):
                mdl = lgb.LGBMRegressor(objective="quantile", alpha=q, min_child_samples=20, verbose=-1,
                                        **self.params, **self._mono(scenario))
                mdl.fit(X[m], Y[m, h])
                self.models[(h, qi)] = mdl
        return self

    def predict(self, ps, origins, H, scenario):
        X = self._features(ps, origins, H, scenario)
        out = np.full((len(origins), H, len(QS)), np.nan)
        for (h, qi), mdl in self.models.items():
            if qi == -1:  # point mode: mean + held-out residual quantiles
                out[:, h, :] = (ps.y[origins] + mdl.predict(X))[:, None] + self.offsets[h][None, :]
            else:
                out[:, h, qi] = ps.y[origins] + mdl.predict(X)
        fs = self.fitted_steps(H)
        for h in range(H):  # linear interpolation over horizon for steps without their own model
            if h not in fs:
                lo, hi = max(f for f in fs if f < h), min(f for f in fs if f > h)
                w = (h - lo) / (hi - lo)
                out[:, h] = (1 - w) * out[:, lo] + w * out[:, hi]
        return np.sort(out, axis=2)  # repair quantile crossing


# ------------------------------------------------------------------ foundation models
class Chronos2(Forecaster):
    """Amazon Chronos-2 (120M). Zero-shot by default; LoRA fine-tuning with fit(..., finetune=True)."""
    name = "chronos2"

    def __init__(self, ctx: int = 192, model_id: str = "amazon/chronos-2", device: str = "cpu",
                 finetune: bool = False, ft_steps: int = 300, batch_size: int = 64, ft_batch: int = 32,
                 ft_mode: str = "lora", ft_lr: float = 1e-4):
        from chronos import Chronos2Pipeline
        self.ctx, self.batch_size = ctx, batch_size
        self._load = lambda: Chronos2Pipeline.from_pretrained(model_id, device_map=device)
        self.pipe = self._load()
        self.finetune, self.ft_steps, self.ft_batch = finetune, ft_steps, ft_batch
        self.ft_mode, self.ft_lr = ft_mode, ft_lr
        self.needs_fit = finetune
        if finetune:
            self.name = "chronos2_lora"

    def _inputs(self, ps, origins, H, scenario, with_future=True):
        sc = SCENARIOS[scenario]
        items = []
        for i in origins:
            s = slice(max(0, i + 1 - self.ctx), i + 1)
            d = {"target": ps.y[s].astype(np.float32)}
            if sc["past"]:
                d["past_covariates"] = {c: ps.cov[c][s].astype(np.float32) for c in sc["past"]}
            if sc["future"] and with_future:
                d["future_covariates"] = {c: ps.cov[c][i + 1: i + 1 + H].astype(np.float32) for c in sc["future"]}
            items.append(d)
        return items

    def fit(self, train, H, scenario):
        if not self.finetune:
            return self
        items = []
        for ps, sl in train:
            seg = slice(sl.start, sl.stop)
            d = {"target": ps.y[seg].astype(np.float32)}
            sc = SCENARIOS[scenario]
            if sc["past"]:
                d["past_covariates"] = {c: ps.cov[c][seg].astype(np.float32) for c in sc["past"]}
            if sc["future"]:
                # during training, covariates known into the future are declared with None values
                d["future_covariates"] = {c: None for c in sc["future"]}
            items.append(d)
        self.pipe = self._load().fit(items, prediction_length=H, finetune_mode=self.ft_mode, num_steps=self.ft_steps,
                                  context_length=self.ctx, batch_size=self.ft_batch, learning_rate=self.ft_lr,
                                  output_dir=tempfile.mkdtemp(prefix="chronos2_lora_"))
        return self

    def predict(self, ps, origins, H, scenario):
        out = np.empty((len(origins), H, len(QS)))
        for b in range(0, len(origins), self.batch_size):
            o = origins[b: b + self.batch_size]
            qs, _ = self.pipe.predict_quantiles(self._inputs(ps, o, H, scenario), prediction_length=H,
                                                quantile_levels=QS.tolist())
            for k, q in enumerate(qs):
                out[b + k] = np.asarray(q)[0]  # (H, Q) for the single target variate
        return np.sort(out, axis=2)


class NHiTSLite(Forecaster):
    """Trained deep baseline: a global N-HiTS-style multi-rate MLP quantile forecaster (in-house, PyTorch).
    Three blocks see the last `lags` CGM values max-pooled at rates 4, 2 and 1; their quantile outputs are
    summed (hierarchical interpolation is replaced by direct multi-horizon heads). Trained with pinball loss
    on glucose changes relative to the last reading, early-stopped on an inner hold-out (last 20%)."""
    name = "nhits"
    needs_fit = True

    def __init__(self, lags: int = 96, hidden: int = 256, epochs: int = 30, lr: float = 1e-3, seed: int = 0,
                 scale: float = 50.0, fit_stride: int = 1):
        self.lags, self.hidden, self.epochs, self.lr, self.seed = lags, hidden, epochs, lr, seed
        self.scale, self.fit_stride = scale, fit_stride

    def _x(self, ps, origins):
        y = ffill(ps.y)
        X = np.stack([y[o + 1 - self.lags: o + 1] for o in origins]) - y[origins][:, None]
        return np.nan_to_num(X / self.scale)

    def _xy(self, train, H):
        Xs, Ys = [], []
        for ps, sl in train:
            o = valid_origins(ps, sl, self.lags + 1, H, self.fit_stride)
            if len(o):
                Xs.append(self._x(ps, o))
                Ys.append(np.stack([ps.y[o + h] - ps.y[o] for h in range(1, H + 1)], 1) / self.scale)
        return np.vstack(Xs).astype(np.float32), np.vstack(Ys).astype(np.float32)

    def _net(self, H):
        import torch
        import torch.nn as nn
        lags, hid, Q = self.lags, self.hidden, len(QS)

        class Block(nn.Module):
            def __init__(self, k):
                super().__init__()
                self.pool = nn.MaxPool1d(k, k) if k > 1 else nn.Identity()
                self.mlp = nn.Sequential(nn.Linear(lags // k, hid), nn.ReLU(), nn.Linear(hid, hid), nn.ReLU(),
                                         nn.Linear(hid, H * Q))

            def forward(self, x):
                return self.mlp(self.pool(x.unsqueeze(1)).squeeze(1))

        class Net(nn.Module):
            def __init__(self):
                super().__init__()
                self.blocks = nn.ModuleList([Block(4), Block(2), Block(1)])

            def forward(self, x):
                return sum(b(x) for b in self.blocks).view(-1, H, Q)

        torch.manual_seed(self.seed)
        return Net()

    def fit(self, train, H, scenario):
        import torch
        torch.set_num_threads(2)
        inner_tr, inner_va = [], []
        for ps, sl in train:
            cut = sl.start + int(0.8 * (sl.stop - sl.start))
            inner_tr.append((ps, slice(sl.start, cut)))
            inner_va.append((ps, slice(cut, sl.stop)))
        Xt, Yt = self._xy(inner_tr, H)
        Xv, Yv = self._xy(inner_va, H)
        q = torch.tensor(QS, dtype=torch.float32)

        def loss_fn(P, Y):
            m = ~torch.isnan(Y)
            r = torch.nan_to_num(Y).unsqueeze(-1) - P
            l = torch.maximum(q * r, (q - 1) * r).mean(-1)
            return (l * m).sum() / m.sum()

        net = self._net(H)
        opt = torch.optim.Adam(net.parameters(), lr=self.lr)
        Xt_, Yt_, Xv_, Yv_ = map(torch.tensor, (Xt, Yt, Xv, Yv))
        g = torch.Generator().manual_seed(self.seed)
        best, best_state, bad = np.inf, None, 0
        for ep in range(self.epochs):
            net.train()
            perm = torch.randperm(len(Xt_), generator=g)
            for i in range(0, len(perm), 256):
                b = perm[i:i + 256]
                opt.zero_grad()
                loss_fn(net(Xt_[b]), Yt_[b]).backward()
                opt.step()
            net.eval()
            with torch.no_grad():
                v = float(loss_fn(net(Xv_), Yv_))
            if v < best - 1e-5:
                best, bad = v, 0
                best_state = {k: t.clone() for k, t in net.state_dict().items()}
            else:
                bad += 1
                if bad >= 4:
                    break
        net.load_state_dict(best_state)
        self.net, self.H, self.epochs_run = net.eval(), H, ep + 1
        return self

    def predict(self, ps, origins, H, scenario):
        import torch
        with torch.no_grad():
            P = self.net(torch.tensor(self._x(ps, origins).astype(np.float32))).numpy() * self.scale
        return np.sort(ps.y[origins][:, None, None] + P, axis=2)


class TimesFM25(Forecaster):
    """Google TimesFM 2.5 (200M), univariate zero-shot. Covariates via XReg are a separate head
    (timesfm[xreg]); add them in forecast_with_covariates if you include TimesFM in RQ1.
    Requires: pip install timesfm[torch]. Not exercised in the sandbox build."""
    name = "timesfm25"

    def __init__(self, ctx: int = 192):
        import timesfm
        self.ctx = ctx
        self.m = timesfm.TimesFM_2p5_200M_torch.from_pretrained("google/timesfm-2.5-200m-pytorch")
        self.m.compile(timesfm.ForecastConfig(max_context=ctx, max_horizon=128, per_core_batch_size=64, normalize_inputs=True,
                                              use_continuous_quantile_head=True, fix_quantile_crossing=True))

    def predict(self, ps, origins, H, scenario):
        y = ffill(ps.y)
        _, q = self.m.forecast(horizon=H, inputs=[y[i + 1 - self.ctx: i + 1] for i in origins])
        q = np.asarray(q)[:, :H, 1:]  # drop mean column -> deciles 0.1..0.9
        dec = np.linspace(0.1, 0.9, 9)
        out = np.stack([[np.interp(QS, dec, q[n, h], left=None, right=None) for h in range(H)]
                        for n in range(len(origins))])
        # extrapolate tails linearly from the 0.1-0.9 spread
        spread = (q[:, :, -1] - q[:, :, 0])[..., None]
        out[..., QS < 0.1] = q[:, :, [0]] - spread * (0.1 - QS[QS < 0.1]) / 0.8
        out[..., QS > 0.9] = q[:, :, [-1]] + spread * (QS[QS > 0.9] - 0.9) / 0.8
        return np.sort(out, axis=2)


class PluginModel(Forecaster):
    """Wrap your own model (e.g., BiLSTM-TCN / SafeGluco) by passing a callable
    f(ps, origins, H, scenario) -> (n, H, Q) and, optionally, a fit callable."""

    def __init__(self, name, predict_fn, fit_fn=None):
        self.name, self._p, self._f = name, predict_fn, fit_fn
        self.needs_fit = fit_fn is not None

    def fit(self, train, H, scenario):
        if self._f:
            self._f(train, H, scenario)
        return self

    def predict(self, ps, origins, H, scenario):
        return self._p(ps, origins, H, scenario)


def timed_predict(model, ps, origins, H, scenario):
    t0 = time.perf_counter()
    q = model.predict(ps, origins, H, scenario)
    return q, (time.perf_counter() - t0) / max(1, len(origins)) * 1000.0  # ms per forecast


class FMPhysioHybrid(Forecaster):
    """Foundation model + physiological residual corrector (proposed hybrid).

    The TSFM supplies the probabilistic shape from glucose history; a global gradient-boosted
    corrector learns the median residual from physiological covariates (IOB, COB, HR, steps,
    announced carbs/bolus). Quantiles are shifted by the predicted residual and then conformalised
    in evaluate.py. Rationale: zero-shot TSFMs may under-use covariates (see physio.py audit)."""
    needs_fit = True

    def __init__(self, fm: Forecaster, fit_stride: int = 4):
        self.fm, self.fit_stride = fm, fit_stride
        self.name = f"{fm.name}+physio"
        self.corr = LGBMQuantile(n_estimators=200)

    def fit(self, train, H, scenario):
        import lightgbm as lgb
        Xs, Rs = [], []
        ctx = getattr(self.fm, "ctx", 96)
        for ps, sl in train:
            o = valid_origins(ps, sl, ctx, H, self.fit_stride)
            if len(o) == 0:
                continue
            q = self.fm.predict(ps, o, H, scenario)
            Y = np.stack([ps.y[o + h] for h in range(1, H + 1)], 1)
            Xs.append(self.corr._features(ps, o, H, scenario))
            Rs.append(Y - q[..., int(np.argmin(np.abs(QS - 0.5)))])
        X, R = np.vstack(Xs), np.vstack(Rs)
        self.models = []
        for h in range(H):
            m = ~np.isnan(R[:, h])
            mdl = lgb.LGBMRegressor(objective="huber", n_estimators=200, learning_rate=0.05, num_leaves=15,
                                    min_child_samples=30, verbose=-1)
            mdl.fit(X[m], R[m, h])
            self.models.append(mdl)
        return self

    def predict(self, ps, origins, H, scenario):
        q = self.fm.predict(ps, origins, H, scenario)
        X = self.corr._features(ps, origins, H, scenario)
        shift = np.stack([mdl.predict(X) for mdl in self.models], 1)
        return q + shift[..., None]



class SimAugmented(Forecaster):
    """Wraps a trainable forecaster and adds simulator series with randomized (glucose-independent)
    meals and boluses to its training data, so that announced-input effects are identifiable."""
    needs_fit = True

    def __init__(self, base: Forecaster, sim_dir: str, min_days: float = 9):
        import glob
        import os
        from .data import build_series, load_patient
        self.base = base
        self.name = base.name + "_simaug"
        self.sim = []
        for f in sorted(glob.glob(os.path.join(sim_dir, "*.csv"))):
            ps = build_series("SIM" + os.path.basename(f)[3:-4], load_patient(f), "native15")
            if len(ps.y) >= min_days * 96:
                self.sim.append((ps, slice(0, len(ps.y))))

    def fit(self, train, H, scenario):
        self.base.fit(list(train) + self.sim, H, scenario)
        return self

    def predict(self, ps, origins, H, scenario):
        return self.base.predict(ps, origins, H, scenario)
