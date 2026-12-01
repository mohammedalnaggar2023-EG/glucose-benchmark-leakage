#!/usr/bin/env bash
cd ${WORK:-$HOME}/hypotsfm; export PYTHONPATH=$PWD
D=${WORK:-$HOME}/data/mbn; R=${WORK:-$HOME}/runs_mbn; O=${WORK:-$HOME}/res_mbn
F="python3 -m hypotsfm.run_forecasts --data_dir $D --protocol sub15 --horizon_min 120 --stride 4 --out $R"
$F --models persistence,chronos2,chronos2_ctx7d,timesfm25 --scenarios C0_cgm_only
$F --models lgbm --scenarios C0_cgm_only,C4_announced
echo FC_DONE
python3 -m hypotsfm.run_audit --data_dir $D --protocol sub15 --sim_rand_dir ${WORK:-$HOME}/data/sim_rand --with_chronos --stride 8 --out $O/real_audit.csv
echo ALL_DONE
