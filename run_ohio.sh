#!/usr/bin/env bash
# External validation on OhioT1DM (requires the OhioT1DM data use agreement). Usage: ./run_ohio.sh /path/to/OhioT1DM
# Same design as the MetaboNet analyses: detector, leakage on re-created interpolation, leakage-free benchmark,
# covariate scenarios, calibration and alarms. OhioT1DM test files cover about the last 10 days per patient.
set -e; cd "$(dirname "$0")"; export PYTHONPATH=$PWD
X=${1:?path to the OhioT1DM XML folder}; D=data/ohio
python3 -m hypotsfm.ohio --xml_dir "$X" --out $D
python3 -m hypotsfm.detect $D/*.csv --out res_ohio_detect.csv || true
F="python3 -m hypotsfm.run_forecasts --data_dir $D --protocol sub15 --horizon_min 120 --stride 4 --test_days 10 --out runs_ohio"
$F --models persistence,chronos2,chronos2_ctx7d,timesfm25,nhits --scenarios C0_cgm_only
$F --models lgbm --scenarios C0_cgm_only,C4_announced,C5_announced_next
$F --models chronos2_ftlpo500 --scenarios C0_cgm_only
python3 -m hypotsfm.run_sim leakage --sim_dir $D --out res_ohio --extra_models timesfm25,lgbm --stride 10 --min_days 9 --suffix _ohio_all4
python3 -m hypotsfm.evaluate --runs runs_ohio --out results_ohio --score real --align_origins --ref sub15-real__chronos2__C0_cgm_only \
  --include 'sub15-real__(persistence|lgbm|nhits|timesfm25|chronos2|chronos2_ctx7d|chronos2_ftlpo500)__C0_cgm_only'
echo "done: results_ohio/, res_ohio/"
