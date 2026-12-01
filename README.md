# hypotsfm — code for “What glucose-forecasting benchmarks miss: interpolation leakage, future-covariate leakage and confounded insulin responses in time-series foundation models”

Code and results for the paper by Mohamad Khalil Elnagar et al. (Menoufia University). Related HUPA-UCM study:
Diaz-Velazco et al., *Technologies* 2026, 14(7):399 (HUPA-UCM, CGM-only, 30-min point forecasts).

## Data
HUPA-UCM Diabetes Dataset (Hidalgo et al., *Data in Brief* 55:110559, 2024), open on Mendeley Data,
DOI 10.17632/3hbcscwz44.1. Download the **Preprocessed** folder (25 CSVs, ~27 MB) into `data/`.
External validation: DCLP3 (public.jaeb.org) and OhioT1DM (data-use agreement) need loaders with the same
column names (`time;glucose;calories;heart_rate;steps;basal_rate;bolus_volume_delivered;carb_input`).

## Key design choices
* **Leakage-free protocol (`native15`).** HUPA-UCM CGM is 15-min data linearly interpolated to 5 min, so a
  5-min context ending between two readings contains the *next* real reading. `data.flag_real_readings`
  recovers the real readings; all origins and scored targets are real readings on a 15-min grid.
  `interp5 --origins all` reproduces the earlier protocol for the leakage audit.
* **One output format.** Every model returns 9 quantiles; intervals, conformal calibration and
  hypoglycemia probabilities are computed identically for all models.
* **Splits.** Per patient chronological 60/20/20 (train/calibration/test). Global models use K-fold
  leave-patients-out (never see the test patient).

## Modules
| file | content |
|---|---|
| data.py | loading, real-reading recovery, 15-min causal grid, IOB/COB, covariate scenarios C0–C4 |
| models.py | persistence, ARIMA, LightGBM-quantile (global/local), Chronos-2 (zero-shot, LoRA global/local), TimesFM-2.5, Chronos-2 + physiological residual hybrid, plug-in wrapper for your own model (e.g. BiLSTM-TCN) |
| conformal.py | CQR, Mondrian CQR by glycemic regime, ACI |
| metrics.py | RMSE/MAE/MARD, weighted quantile loss, Clarke & Parkes grids, coverage/width/Winkler, P(glucose<70), AUROC/AUPRC/Brier/ECE, event-level alarms (sensitivity, false alarms/day, lead time), decision curves |
| stats.py | Diebold–Mariano (HLN), Friedman + Nemenyi |
| physio.py, run_audit.py | counterfactual physiological-consistency audit |
| run_forecasts.py, evaluate.py | experiment driver and evaluation (CSV tables + summary.md) |
| synthetic.py | synthetic HUPA-format data for smoke tests only |

## Run
Shell scripts use `$WORK` as the parent folder of `hypotsfm/`, `data/` and the run folders (default `$HOME`).
```bash
pip install -r requirements.txt
export PYTHONPATH=$PWD
python -m pytest -q tests                      # unit tests
python -m hypotsfm.synthetic --out /tmp/syn    # optional smoke test data
DEV=cuda ./run_all.sh                          # full plan on data/
```
Colab: upload the repo + `data/`, set runtime to GPU, `!pip install -r requirements.txt`, then `!DEV=cuda bash run_all.sh`.

## Before reporting
* Verify Parkes zone vertices against R `ega::getParkesZones` (see metrics.py).
* Check the TimesFM-2.5 adapter against the installed `timesfm` version (not exercised in the build sandbox).
* Smoke-test numbers from synthetic data carry no scientific meaning.

## External validation (MetaboNet v1.2 holdout)
MetaboNet data are not redistributed; download `test.parquet` from metabo-net.org.
```bash
# 1. select 62 subjects stratified by source study, last 21 days, HUPA-format CSVs (streaming, low memory)
python -m hypotsfm.metabonet --parquet test.parquet --out data/mbn --n 60 --keep_days 21 --min_cov 0.85 --seed 0
# 2. leakage decomposition on native 5-min CGM (re-creates HUPA-UCM's 15-min -> 5-min interpolation)
python -m hypotsfm.run_sim leakage --sim_dir data/mbn --out res_mbn --stride 4 --min_days 9
# 3. leakage-free benchmark on the fixed-phase 15-min subsample (protocol sub15)
F="python -m hypotsfm.run_forecasts --data_dir data/mbn --protocol sub15 --horizon_min 120 --stride 4 --out runs_mbn"
$F --models persistence,chronos2,chronos2_ctx7d,timesfm25 --scenarios C0_cgm_only
$F --models lgbm --scenarios C0_cgm_only,C4_announced
python -m hypotsfm.evaluate --runs runs_mbn --out results_mbn --score real --align_origins \
       --ref sub15-real__chronos2__C0_cgm_only --n_boot 2000
# 4. real-data intervention check
python -m hypotsfm.run_audit --data_dir data/mbn --protocol sub15 --sim_rand_dir data/sim_rand \
       --with_chronos --stride 8 --out res_mbn/real_audit.csv
```
`results/mbn_selection.csv` lists the sampled MetaboNet subject identifiers; `results/results_mbn` and
`results/res_mbn` hold the outputs reported in the manuscript (Tables 3b, 4b and 7b).


## Analysis update v2 (Nov 2026): new modules and analyses
| file | content |
|---|---|
| detect.py | interpolation detector for any CGM file (`python -m hypotsfm.detect data/*.csv --sep ";"`) |
| hovorka.py | second simulator (Hovorka model): cohorts, paired counterfactuals, interventional audit |
| models.py | + LightGBM-L2 and monotone (sign-constrained) LightGBM, N-HiTS-style deep baseline, pooled LoRA fine-tuning (`chronos2_ft500`) |
| data.py | + scenario C5 (causal next-step announcement) |
| run_sim.py | leakage decomposition for TimesFM 2.5 and LightGBM (`--extra_models`) |
| figures_v2.py | figures of the revised manuscript |

Results of the revision are in `results/v2/` (leakage table, covariate analysis by insulin-input group, literature audit, calibration, Hovorka audit, figures).

## Analysis update v3 (Nov 2026): further checks
| item | what changed | where |
|---|---|---|
| Fine-tuning out-of-patient | `chronos2_ftlpo500`: one LoRA adapter per fold, trained on other patients only | models.py / run_forecasts.py; results/v3/results_v3_hupa, results_v3_mbn |
| Same-origin leakage | all four models scored on identical origins per cohort | res/sim_leakage_long_*_all4.csv, res/leakage_table_v3.csv |
| Sample size | MetaboNet extension cohort (219 more subjects = all 281 eligible); HUPA-UCM 10-day test window (`--test_days_max`) | results_v3_mbx, results_v3_hupa_ext |
| MetaboNet subject key | ids are unique only within a study: converter now keys subjects by (id, source study); windows verified | metabonet.py; res/*_window_check.csv |
| Hovorka validation | Euler vs LSODA, clamp-type pharmacodynamics, dosing-rule consistency, glycaemic face validity | hovorka_validate.py; res/hovorka_*.csv |
| Literature audit | full-text OpenAlex search added; MetaboNet redistributes the interpolated HUPA-UCM records | res/detect_metabonet_hupa.csv |

Exact commands: `results/exact_run_commands.sh` (section "revision v3"). Tests: `python -m pytest tests` (7 tests).

## Analysis update v4 (Dec 2026): follow-up analyses
- Online Mondrian CQR (`results/v3/scripts/online_mondrian.py`, Table S5b): reaches 90% low-range coverage for zero-shot Chronos-2 on MetaboNet.
- Second, adult-calibrated Hovorka cohort (`hovorka make --si_scale 0.5 --cv_scale 1.5 --miss_p 0.15 --carb_err 0.4`; S8.2).
- Fine-tuning sensitivity: full fine-tuning (`chronos2_lpofull500`) and LoRA with 7-day context (`chronos2_ctx7d_ftlpo500`); results in `results/v3/results_v4_ft`.
- Graphical abstract: `results/v3/figures_v3/graphical_abstract.png/.pdf`.
- OhioT1DM external validation, ready to run once the data use agreement is in place: `./run_ohio.sh /path/to/OhioT1DM` (converter `hypotsfm/ohio.py`, tested on synthetic XML).
