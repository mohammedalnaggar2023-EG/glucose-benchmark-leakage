#!/usr/bin/env bash
# Full experiment plan. Put the 25 HUPA-UCM "Preprocessed" CSVs in data/hupa first.
# GPU recommended for Chronos-2 (DEV=cuda). Every step writes into runs_*/ and results_*/.
set -e
D=${D:-data/hupa}; DEV=${DEV:-cpu}
export PYTHONPATH=$PWD
F="python -m hypotsfm.run_forecasts --data_dir $D --device $DEV"

# E1 leakage audit on real data (5-min interpolated grid vs real-reading origins vs native 15-min)
$F --protocol interp5 --origins all  --models persistence,chronos2 --scenarios C0_cgm_only --horizon_min 60 --ctx_hours 24 --stride 2 --out runs_leak
$F --protocol interp5 --origins real --models persistence,chronos2 --scenarios C0_cgm_only --horizon_min 60 --ctx_hours 24 --out runs_leak
$F --protocol native15 --models persistence,chronos2 --scenarios C0_cgm_only --horizon_min 60 --ctx_hours 24 --out runs_leak
python -m hypotsfm.evaluate --runs runs_leak --out results_leak_all  --score all  --horizons_min 30,60
python -m hypotsfm.evaluate --runs runs_leak --out results_leak_real --score real --horizons_min 30,60

# E2-E5 main benchmark (leakage-free), 30/60/120 min
$F --models persistence,arima,chronos2,chronos2_ctx7d --scenarios C0_cgm_only --horizon_min 120 --out runs_main
$F --models lgbm --scenarios C0_cgm_only,C2_physio_past,C4_announced --horizon_min 120 --out runs_main
$F --models lgbm_local --scenarios C0_cgm_only,C2_physio_past --horizon_min 120 --out runs_main
$F --models chronos2 --scenarios C2_physio_past,C3_physio_tod,C4_announced --horizon_min 120 --out runs_main
$F --models chronos2_physio_hybrid --scenarios C2_physio_past,C4_announced --horizon_min 120 --out runs_main
# optional, GPU: $F --models chronos2_lora_global,chronos2_lora_local,timesfm25 --scenarios C0_cgm_only --horizon_min 120 --out runs_main
python -m hypotsfm.evaluate --runs runs_main --out results_main --score real --ref native15-real__chronos2__C0_cgm_only
python -m hypotsfm.evaluate --runs runs_main --out results_main_no0001 --score real --exclude_patients HUPA0001P

# E6 simulator experiments (UVA/Padova-type model, simglucose)
python -c "from hypotsfm.sim import simulate_cohort; simulate_cohort('data/sim', days=12, seed=100)"
python -m hypotsfm.run_sim leakage --sim_dir data/sim --out results_sim
python -m hypotsfm.run_sim interventional --sim_dir data/sim --out results_sim
