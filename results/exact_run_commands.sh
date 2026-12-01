#!/usr/bin/env bash
cd ${WORK:-$HOME}/hypotsfm; export PYTHONPATH=$PWD
D=${WORK:-$HOME}/data/hupa; R=${WORK:-$HOME}/runs_real; L=${WORK:-$HOME}/runs_leak
F="python3 -m hypotsfm.run_forecasts --data_dir $D"
$F --models persistence,chronos2 --scenarios C0_cgm_only --horizon_min 120 --stride 2 --out $R
$F --protocol interp5 --origins all  --models persistence,chronos2 --scenarios C0_cgm_only --horizon_min 60 --ctx_hours 24 --stride 4 --out $L
$F --protocol interp5 --origins real --models persistence,chronos2 --scenarios C0_cgm_only --horizon_min 60 --ctx_hours 24 --stride 2 --out $L
$F --protocol native15 --models persistence,chronos2 --scenarios C0_cgm_only --horizon_min 60 --ctx_hours 24 --stride 2 --out $L
echo LEAK_DONE
$F --models lgbm --scenarios C0_cgm_only,C2_physio_past,C4_announced --horizon_min 120 --stride 2 --out $R
$F --models chronos2 --scenarios C2_physio_past,C4_announced --horizon_min 120 --stride 2 --out $R
$F --models chronos2_physio_hybrid --scenarios C4_announced --horizon_min 120 --stride 2 --out $R
echo CORE_DONE
$F --models arima,chronos2_ctx7d --scenarios C0_cgm_only --horizon_min 120 --stride 2 --out $R
$F --models lgbm_local --scenarios C0_cgm_only,C2_physio_past --horizon_min 120 --stride 2 --out $R
$F --models chronos2 --scenarios C3_physio_tod --horizon_min 120 --stride 2 --out $R
echo ALL_DONE
#!/usr/bin/env bash
cd ${WORK:-$HOME}/hypotsfm; export PYTHONPATH=$PWD
D=${WORK:-$HOME}/data/hupa; R=${WORK:-$HOME}/runs_real
F="python3 -m hypotsfm.run_forecasts --data_dir $D"
$F --models chronos2 --scenarios C2_physio_past,C4_announced --horizon_min 120 --stride 4 --out $R
$F --models chronos2_physio_hybrid --scenarios C4_announced --horizon_min 120 --stride 4 --out $R
echo CORE_DONE
$F --models arima,chronos2_ctx7d --scenarios C0_cgm_only --horizon_min 120 --stride 2 --out $R
$F --models lgbm_local --scenarios C0_cgm_only,C2_physio_past --horizon_min 120 --stride 2 --out $R
$F --models chronos2 --scenarios C3_physio_tod --horizon_min 120 --stride 4 --out $R
echo ALL_DONE
python3 -m hypotsfm.run_forecasts --data_dir $D --models timesfm25 --scenarios C0_cgm_only --horizon_min 120 --stride 4 --out $R
SIM_RAND_DIR=data/sim_rand python3 -m hypotsfm.run_forecasts --data_dir $D --models lgbm_simaug --scenarios C4_announced --horizon_min 120 --stride 2 --out $R
python3 -m hypotsfm.evaluate --runs $R --out results_main --score real --align_origins --ref native15-real__chronos2__C0_cgm_only
python3 -m hypotsfm.run_sim leakage --sim_dir data/sim --out results_sim --stride 2
python3 -m hypotsfm.run_sim interventional --sim_dir data/sim --out results_sim --n_origins 12 --skip_hybrid
python3 -m hypotsfm.run_sim remedy --sim_dir data/sim --rand_dir data/sim_rand --out results_sim --regimes obs,rand,both --folds 4 --skip_hybrid
python3 -m hypotsfm.run_audit --data_dir $D --sim_rand_dir data/sim_rand --with_chronos --stride 8 --out results_main/real_audit.csv
#!/usr/bin/env bash
cd ${WORK:-$HOME}/hypotsfm; export PYTHONPATH=$PWD
D=${WORK:-$HOME}/data/mbn; R=${WORK:-$HOME}/runs_mbn; O=${WORK:-$HOME}/res_mbn
F="python3 -m hypotsfm.run_forecasts --data_dir $D --protocol sub15 --horizon_min 120 --stride 4 --out $R"
$F --models persistence,chronos2,chronos2_ctx7d,timesfm25 --scenarios C0_cgm_only
$F --models lgbm --scenarios C0_cgm_only,C4_announced
echo FC_DONE
python3 -m hypotsfm.run_audit --data_dir $D --protocol sub15 --sim_rand_dir ${WORK:-$HOME}/data/sim_rand --with_chronos --stride 8 --out $O/real_audit.csv
echo ALL_DONE

# ---- v2 revision (30 Nov 2026) ----
# run_v2a.sh
cd ${WORK:-$HOME}/hypotsfm; export PYTHONPATH=$PWD; export SIM_RAND_DIR=${WORK:-$HOME}/data/sim_rand
F="python3 -m hypotsfm.run_forecasts --horizon_min 120"
$F --data_dir ${WORK:-$HOME}/data/hupa --models lgbm_l2,lgbm_mono,lgbm_mono_simaug --scenarios C4_announced --stride 2 --out ${WORK:-$HOME}/runs_real
echo HUPA_MONO_FC
$F --data_dir ${WORK:-$HOME}/data/mbn --protocol sub15 --models lgbm_l2,lgbm_mono,lgbm_mono_simaug --scenarios C4_announced --stride 4 --out ${WORK:-$HOME}/runs_mbn
echo MBN_MONO_FC
python3 -m hypotsfm.run_audit --data_dir ${WORK:-$HOME}/data/hupa --only_mono --sim_rand_dir $SIM_RAND_DIR --stride 8 --out ${WORK:-$HOME}/res_v2/audit_mono_hupa.csv
python3 -m hypotsfm.run_audit --data_dir ${WORK:-$HOME}/data/mbn --protocol sub15 --only_mono --sim_rand_dir $SIM_RAND_DIR --stride 8 --out ${WORK:-$HOME}/res_v2/audit_mono_mbn.csv
echo ALL_DONE
# run_chain.sh
cd ${WORK:-$HOME}/hypotsfm; export PYTHONPATH=$PWD; export SIM_RAND_DIR=${WORK:-$HOME}/data/sim_rand; export FT_STEPS=100
F="python3 -m hypotsfm.run_forecasts --horizon_min 120"
echo START_C5
$F --data_dir ${WORK:-$HOME}/data/hupa --models lgbm,lgbm_mono --scenarios C5_announced_next --stride 2 --out ${WORK:-$HOME}/runs_real
$F --data_dir ${WORK:-$HOME}/data/mbn --protocol sub15 --models lgbm,lgbm_mono --scenarios C5_announced_next --stride 4 --out ${WORK:-$HOME}/runs_mbn
echo C5_FC_DONE
$F --data_dir ${WORK:-$HOME}/data/hupa --models nhits --scenarios C0_cgm_only --stride 2 --out ${WORK:-$HOME}/runs_real
$F --data_dir ${WORK:-$HOME}/data/mbn --protocol sub15 --models nhits --scenarios C0_cgm_only --stride 4 --out ${WORK:-$HOME}/runs_mbn
echo NHITS_DONE
python3 -m hypotsfm.hovorka audit --obs ${WORK:-$HOME}/data/hov_obs --rand ${WORK:-$HOME}/data/hov_rand --out ${WORK:-$HOME}/res_v2/hovorka_audit.csv --folds 4 --n_origins 12
echo HOV_DONE
python3 -m hypotsfm.run_sim leakage --sim_dir ${WORK:-$HOME}/data/mbn --out ${WORK:-$HOME}/res_v2 --no_fm --extra_models timesfm25,lgbm --stride 10 --min_days 9 --suffix _mbn_extra
echo MBN_LEAK_DONE
python3 -m hypotsfm.run_sim leakage --sim_dir ${WORK:-$HOME}/data/sim --out ${WORK:-$HOME}/res_v2 --no_fm --extra_models timesfm25,lgbm --stride 10 --min_days 9 --suffix _sim_extra
echo SIM_LEAK_DONE
D=${WORK:-$HOME}/data/hupa; L=${WORK:-$HOME}/runs_leak
G="python3 -m hypotsfm.run_forecasts --data_dir $D --scenarios C0_cgm_only --horizon_min 60 --ctx_hours 24"
$G --protocol interp5 --origins all  --models lgbm,timesfm25 --stride 4 --out $L
$G --protocol interp5 --origins real --models lgbm,timesfm25 --stride 2 --out $L
$G --protocol native15 --models lgbm,timesfm25 --stride 2 --out $L
echo HUPA_LEAK_DONE
$F --data_dir ${WORK:-$HOME}/data/hupa --models chronos2_ft --scenarios C0_cgm_only --stride 2 --out ${WORK:-$HOME}/runs_real
echo FT_HUPA_DONE
python3 -m hypotsfm.run_audit --data_dir ${WORK:-$HOME}/data/mbn --protocol sub15 --scenario C5_announced_next --mono --stride 8 --out ${WORK:-$HOME}/res_v2/audit_c5_mbn.csv
echo AUDIT_C5_DONE
$F --data_dir ${WORK:-$HOME}/data/mbn --protocol sub15 --models chronos2_ft --scenarios C0_cgm_only --stride 4 --out ${WORK:-$HOME}/runs_mbn
echo ALL_DONE
# run_chain2.sh
echo HOV_DONE
cd ${WORK:-$HOME}/hypotsfm; export PYTHONPATH=$PWD; export FT_STEPS=100
F="python3 -m hypotsfm.run_forecasts --horizon_min 120"
$F --data_dir ${WORK:-$HOME}/data/hupa --models chronos2_ft --scenarios C0_cgm_only --stride 2 --out ${WORK:-$HOME}/runs_real
echo FT_HUPA_DONE
$F --data_dir ${WORK:-$HOME}/data/mbn --protocol sub15 --models chronos2_ft --scenarios C0_cgm_only --stride 4 --out ${WORK:-$HOME}/runs_mbn
echo FT_MBN_DONE
python3 -m hypotsfm.run_sim leakage --sim_dir ${WORK:-$HOME}/data/mbn --out ${WORK:-$HOME}/res_v2 --no_fm --extra_models timesfm25,lgbm --stride 10 --min_days 9 --suffix _mbn_extra
echo MBN_LEAK_DONE
python3 -m hypotsfm.run_sim leakage --sim_dir ${WORK:-$HOME}/data/sim --out ${WORK:-$HOME}/res_v2 --no_fm --extra_models timesfm25,lgbm --stride 10 --min_days 9 --suffix _sim_extra
echo SIM_LEAK_DONE
D=${WORK:-$HOME}/data/hupa; L=${WORK:-$HOME}/runs_leak
G="python3 -m hypotsfm.run_forecasts --data_dir $D --scenarios C0_cgm_only --horizon_min 60 --ctx_hours 24"
$G --protocol interp5 --origins all  --models lgbm,timesfm25 --stride 4 --out $L
$G --protocol interp5 --origins real --models lgbm,timesfm25 --stride 2 --out $L
$G --protocol native15 --models lgbm,timesfm25 --stride 2 --out $L
echo HUPA_LEAK_DONE
python3 -m hypotsfm.run_audit --data_dir ${WORK:-$HOME}/data/mbn --protocol sub15 --scenario C5_announced_next --mono --stride 8 --out ${WORK:-$HOME}/res_v2/audit_c5_mbn.csv
echo ALL_DONE
# run_chain3.sh
cd ${WORK:-$HOME}/hypotsfm; export PYTHONPATH=$PWD
F="python3 -m hypotsfm.run_forecasts --horizon_min 120"
$F --data_dir ${WORK:-$HOME}/data/hupa --models chronos2_ft500 --scenarios C0_cgm_only --stride 2 --out ${WORK:-$HOME}/runs_real
$F --data_dir ${WORK:-$HOME}/data/mbn --protocol sub15 --models chronos2_ft500 --scenarios C0_cgm_only --stride 4 --out ${WORK:-$HOME}/runs_mbn
echo ALL_DONE
python -m hypotsfm.hovorka make --out data/hov_obs --n 20 --days 14 --seed 1
python -m hypotsfm.hovorka make --out data/hov_rand --n 20 --days 14 --seed 1 --randomized
python -m hypotsfm.detect data/hupa/*.csv --sep ';' --out res_v2/detect_hupa.csv
python -m hypotsfm.evaluate --runs runs_real --out results_v2_hupa --score real --align_origins --ref native15-real__chronos2__C0_cgm_only --include 'native15-real__(persistence|arima|lgbm|lgbm_local|chronos2|chronos2_ctx7d|timesfm25|nhits|chronos2_ft500)__C0_cgm_only'
python -m hypotsfm.evaluate --runs runs_mbn --out results_v2_mbn --score real --align_origins --ref sub15-real__chronos2__C0_cgm_only --include 'sub15-real__(persistence|lgbm|chronos2|chronos2_ctx7d|timesfm25|nhits|chronos2_ft500)__C0_cgm_only'
python results/v2/cov_analysis.py; python results/v2/leak_table.py; python results/v2/calib_table.py results_v2_mbn sub15-real

# ---------------------------------------------------------------- revision v3 (reviewer round 2)
cd hypotsfm; export PYTHONPATH=$PWD
F="python3 -m hypotsfm.run_forecasts --horizon_min 120"
# 1. leave-patients-out LoRA fine-tuning (5 folds = the folds of the global models)
$F --data_dir data/hupa --models chronos2_ftlpo500 --scenarios C0_cgm_only --stride 2 --out runs_real
$F --data_dir data/mbn --protocol sub15 --models chronos2_ftlpo500 --scenarios C0_cgm_only --stride 4 --out runs_mbn
python3 -m hypotsfm.evaluate --runs runs_real --out results_v3_hupa --score real --align_origins --ref native15-real__chronos2__C0_cgm_only \
  --include 'native15-real__(persistence|arima|lgbm|lgbm_local|chronos2|chronos2_ctx7d|timesfm25|nhits|chronos2_ft500|chronos2_ftlpo500)__C0_cgm_only'
python3 -m hypotsfm.evaluate --runs runs_mbn --out results_v3_mbn --score real --align_origins --ref sub15-real__chronos2__C0_cgm_only \
  --include 'sub15-real__(persistence|lgbm|chronos2|chronos2_ctx7d|timesfm25|nhits|chronos2_ft500|chronos2_ftlpo500)__C0_cgm_only'
# 2. same-origin leakage: all four models in one run per cohort
python3 -m hypotsfm.run_sim leakage --sim_dir data/mbn --out res_v2 --extra_models timesfm25,lgbm --stride 10 --min_days 9 --suffix _mbn_all4
python3 -m hypotsfm.run_sim leakage --sim_dir data/sim --out res_v2 --extra_models timesfm25,lgbm --stride 10 --min_days 9 --suffix _sim_all4
# 3. MetaboNet extension cohort: all other eligible subjects, keyed by (id, study)
python3 -m hypotsfm.metabonet --parquet data/metabonet/test.parquet --out data/mbx --keep_days 21 --min_cov 0.85 \
  --rest_of results/v3/res/mbn_selection_corrected.csv --prefix MBX
python3 -m hypotsfm.detect data/mbx/*.csv --out res_v2/detect_mbx.csv
F2="$F --data_dir data/mbx --protocol sub15 --stride 8 --out runs_mbx"
$F2 --models persistence,chronos2 --scenarios C0_cgm_only
$F2 --models lgbm --scenarios C0_cgm_only,C4_announced,C5_announced_next
python3 -m hypotsfm.run_sim leakage --sim_dir data/mbx --out res_v2 --extra_models timesfm25,lgbm --stride 10 --min_days 9 --suffix _mbx_all4
python3 -m hypotsfm.evaluate --runs runs_mbx --out results_v3_mbx --score real --align_origins --ref sub15-real__chronos2__C0_cgm_only \
  --include 'sub15-real__(persistence|lgbm|chronos2)__C0_cgm_only'
# 4. HUPA-UCM longer test window (up to 10 days, 2 calibration days)
$F --data_dir data/hupa --stride 2 --test_days 3 --test_days_max 10 --cal_days 2 --models persistence,chronos2,timesfm25,lgbm \
  --scenarios C0_cgm_only --out runs_real_ext
python3 -m hypotsfm.evaluate --runs runs_real_ext --out results_v3_hupa_ext --score real --align_origins --ref native15-real__chronos2__C0_cgm_only \
  --include 'native15-real__(persistence|lgbm|chronos2|timesfm25)__C0_cgm_only'
# 5. Hovorka validation (Euler vs LSODA, pharmacodynamics, face validity)
python3 -m hypotsfm.hovorka_validate --obs data/hov_obs --hupa data/hupa --mbn data/mbn --out res_v2
# 6. tables and figures
cd ..; python3 results/v3/scripts/input_semantics.py data/mbx data/mbx_selection.csv res_v2/mbx_input_semantics.csv
python3 results/v3/scripts/verify_mbn_windows.py data/mbn_selection.csv data/mbn res_v2/mbn_window_check.csv
python3 results/v3/scripts/leak_table_v3.py; python3 results/v3/scripts/s3_tables.py; python3 results/v3/scripts/s4_tables.py
python3 results/v3/scripts/cov_ext.py; python3 results/v3/scripts/make_figs_v3.py

# ---------------------------------------------------------------- revision v4 (weakness follow-ups)
cd hypotsfm; export PYTHONPATH=$PWD
# online Mondrian CQR on saved forecasts
python3 ../results/v3/scripts/online_mondrian.py
# second, adult-calibrated Hovorka cohort and its interventional audit
python3 -m hypotsfm.hovorka make --out data/hovB_obs --n 20 --days 14 --seed 1 --si_scale 0.5 --cv_scale 1.5 --miss_p 0.15 --carb_err 0.4
python3 -m hypotsfm.hovorka make --out data/hovB_rand --n 20 --days 14 --seed 1 --si_scale 0.5 --cv_scale 1.5 --miss_p 0.15 --carb_err 0.4 --randomized
python3 -m hypotsfm.hovorka_validate --obs data/hovB_obs --out res_v2/hovB --skip_num
python3 -m hypotsfm.hovorka audit --obs data/hovB_obs --rand data/hovB_rand --out res_v2/hovB/hovorka_audit_B.csv --folds 4 --n_origins 12
# fine-tuning sensitivity (leave-patients-out): LoRA with 7-day context; full fine-tuning (lr 1e-5)
F="python3 -m hypotsfm.run_forecasts --data_dir data/hupa --horizon_min 120 --stride 2 --scenarios C0_cgm_only --out runs_real"
$F --models chronos2_ctx7d_ftlpo500
$F --models chronos2_lpofull500
python3 ../results/v3/scripts/graphical_abstract.py
