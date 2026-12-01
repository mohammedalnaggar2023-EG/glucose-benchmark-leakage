# Results summary
scoring: real readings, alpha=0.1

## Accuracy (mean over patients)
|                                                              |   rmse |   mae |   mard |   wql |
|:-------------------------------------------------------------|-------:|------:|-------:|------:|
| ('native15-real__arima__C0_cgm_only', 30)                    |  19.27 | 13.46 |   9.92 |  7.51 |
| ('native15-real__arima__C0_cgm_only', 60)                    |  35.16 | 25.26 |  18.76 | 13.64 |
| ('native15-real__arima__C0_cgm_only', 120)                   |  55.02 | 41.22 |  31.69 | 21.35 |
| ('native15-real__chronos2__C0_cgm_only', 30)                 |  19.52 | 13.73 |  10.13 |  7.17 |
| ('native15-real__chronos2__C0_cgm_only', 60)                 |  34.4  | 24.81 |  18.5  | 12.67 |
| ('native15-real__chronos2__C0_cgm_only', 120)                |  52.17 | 39.39 |  30.35 | 19.45 |
| ('native15-real__chronos2__C2_physio_past', 30)              |  19.39 | 13.73 |  10.12 |  7.11 |
| ('native15-real__chronos2__C2_physio_past', 60)              |  33.98 | 24.59 |  18.4  | 12.51 |
| ('native15-real__chronos2__C2_physio_past', 120)             |  51.23 | 39.23 |  30.45 | 19.07 |
| ('native15-real__chronos2__C3_physio_tod', 30)               |  19.26 | 13.76 |  10.16 |  7.09 |
| ('native15-real__chronos2__C3_physio_tod', 60)               |  33.8  | 24.57 |  18.42 | 12.52 |
| ('native15-real__chronos2__C3_physio_tod', 120)              |  50.77 | 39.02 |  30.4  | 19.08 |
| ('native15-real__chronos2__C4_announced', 30)                |  19.24 | 13.75 |  10.15 |  7.09 |
| ('native15-real__chronos2__C4_announced', 60)                |  33.66 | 24.47 |  18.38 | 12.46 |
| ('native15-real__chronos2__C4_announced', 120)               |  50.59 | 38.87 |  30.3  | 18.99 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30)           |  18.92 | 13.21 |   9.84 |  6.85 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60)           |  33.04 | 23.63 |  17.73 | 12    |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120)          |  48.85 | 36.89 |  28.68 | 17.84 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30)  |  19.24 | 13.83 |  10.27 |  7.11 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60)  |  33.47 | 24.54 |  18.81 | 12.45 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120) |  50.46 | 38.84 |  30.55 | 18.96 |
| ('native15-real__lgbm__C0_cgm_only', 30)                     |  19.25 | 13.52 |  10.09 |  7.14 |
| ('native15-real__lgbm__C0_cgm_only', 60)                     |  33.91 | 24.52 |  18.78 | 12.76 |
| ('native15-real__lgbm__C0_cgm_only', 120)                    |  51.91 | 40.19 |  31.59 | 19.83 |
| ('native15-real__lgbm__C2_physio_past', 30)                  |  19.28 | 13.54 |  10.11 |  7.07 |
| ('native15-real__lgbm__C2_physio_past', 60)                  |  33.98 | 24.74 |  19.16 | 12.69 |
| ('native15-real__lgbm__C2_physio_past', 120)                 |  52.01 | 40.28 |  31.59 | 19.92 |
| ('native15-real__lgbm__C4_announced', 30)                    |  19.33 | 13.68 |  10.26 |  7.08 |
| ('native15-real__lgbm__C4_announced', 60)                    |  33.92 | 24.91 |  19.24 | 12.63 |
| ('native15-real__lgbm__C4_announced', 120)                   |  52.38 | 40.67 |  32.07 | 19.83 |
| ('native15-real__lgbm_local__C0_cgm_only', 30)               |  20.43 | 14.72 |  11.04 |  7.8  |
| ('native15-real__lgbm_local__C0_cgm_only', 60)               |  35.82 | 26.55 |  20.53 | 13.99 |
| ('native15-real__lgbm_local__C0_cgm_only', 120)              |  54.81 | 43.05 |  35.5  | 22    |
| ('native15-real__lgbm_local__C2_physio_past', 30)            |  20.08 | 14.33 |  10.81 |  7.59 |
| ('native15-real__lgbm_local__C2_physio_past', 60)            |  34.76 | 25.82 |  20.08 | 13.36 |
| ('native15-real__lgbm_local__C2_physio_past', 120)           |  53.04 | 41.05 |  33.8  | 21.21 |
| ('native15-real__persistence__C0_cgm_only', 30)              |  22.9  | 16.28 |  11.85 |  8.81 |
| ('native15-real__persistence__C0_cgm_only', 60)              |  38.44 | 27.95 |  20.59 | 14.79 |
| ('native15-real__persistence__C0_cgm_only', 120)             |  57.98 | 43.55 |  33.14 | 22.47 |
| ('native15-real__timesfm25__C0_cgm_only', 30)                |  18.71 | 13.12 |   9.74 |  6.95 |
| ('native15-real__timesfm25__C0_cgm_only', 60)                |  33.46 | 24.11 |  18.02 | 12.64 |
| ('native15-real__timesfm25__C0_cgm_only', 120)               |  50.43 | 38.25 |  29.52 | 19.28 |

## Accuracy by insulin delivery (CSII vs MDI)
|                                                              |   False |   True |
|:-------------------------------------------------------------|--------:|-------:|
| ('native15-real__arima__C0_cgm_only', 30)                    |   20.02 |  18.69 |
| ('native15-real__arima__C0_cgm_only', 60)                    |   37.3  |  33.48 |
| ('native15-real__arima__C0_cgm_only', 120)                   |   57.24 |  53.28 |
| ('native15-real__chronos2__C0_cgm_only', 30)                 |   20.7  |  18.6  |
| ('native15-real__chronos2__C0_cgm_only', 60)                 |   36.63 |  32.64 |
| ('native15-real__chronos2__C0_cgm_only', 120)                |   53.58 |  51.06 |
| ('native15-real__chronos2__C2_physio_past', 30)              |   20.48 |  18.52 |
| ('native15-real__chronos2__C2_physio_past', 60)              |   36.29 |  32.17 |
| ('native15-real__chronos2__C2_physio_past', 120)             |   52.32 |  50.37 |
| ('native15-real__chronos2__C3_physio_tod', 30)               |   20.2  |  18.52 |
| ('native15-real__chronos2__C3_physio_tod', 60)               |   35.92 |  32.13 |
| ('native15-real__chronos2__C3_physio_tod', 120)              |   51.37 |  50.29 |
| ('native15-real__chronos2__C4_announced', 30)                |   20.2  |  18.49 |
| ('native15-real__chronos2__C4_announced', 60)                |   35.81 |  31.97 |
| ('native15-real__chronos2__C4_announced', 120)               |   51.49 |  49.88 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30)           |   19.97 |  18.09 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60)           |   35.02 |  31.49 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120)          |   49.64 |  48.23 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30)  |   20.15 |  18.53 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60)  |   35.64 |  31.77 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120) |   51.42 |  49.71 |
| ('native15-real__lgbm__C0_cgm_only', 30)                     |   19.82 |  18.8  |
| ('native15-real__lgbm__C0_cgm_only', 60)                     |   35.37 |  32.77 |
| ('native15-real__lgbm__C0_cgm_only', 120)                    |   53.32 |  50.8  |
| ('native15-real__lgbm__C2_physio_past', 30)                  |   19.8  |  18.87 |
| ('native15-real__lgbm__C2_physio_past', 60)                  |   34.72 |  33.39 |
| ('native15-real__lgbm__C2_physio_past', 120)                 |   52.18 |  51.87 |
| ('native15-real__lgbm__C4_announced', 30)                    |   19.86 |  18.91 |
| ('native15-real__lgbm__C4_announced', 60)                    |   34.8  |  33.23 |
| ('native15-real__lgbm__C4_announced', 120)                   |   52.61 |  52.19 |
| ('native15-real__lgbm_local__C0_cgm_only', 30)               |   21.28 |  19.75 |
| ('native15-real__lgbm_local__C0_cgm_only', 60)               |   36.15 |  35.57 |
| ('native15-real__lgbm_local__C0_cgm_only', 120)              |   53.13 |  56.14 |
| ('native15-real__lgbm_local__C2_physio_past', 30)            |   20.95 |  19.39 |
| ('native15-real__lgbm_local__C2_physio_past', 60)            |   35.35 |  34.29 |
| ('native15-real__lgbm_local__C2_physio_past', 120)           |   51.42 |  54.32 |
| ('native15-real__persistence__C0_cgm_only', 30)              |   24.07 |  21.98 |
| ('native15-real__persistence__C0_cgm_only', 60)              |   40.56 |  36.77 |
| ('native15-real__persistence__C0_cgm_only', 120)             |   60.03 |  56.36 |
| ('native15-real__timesfm25__C0_cgm_only', 30)                |   19.66 |  17.97 |
| ('native15-real__timesfm25__C0_cgm_only', 60)                |   35.67 |  31.73 |
| ('native15-real__timesfm25__C0_cgm_only', 120)               |   51.96 |  49.22 |

## 90% interval coverage / width
|                                                                                        |   coverage |   width |
|:---------------------------------------------------------------------------------------|-----------:|--------:|
| ('native15-real__arima__C0_cgm_only', 30, 'aci', 'all')                                |      0.923 |  69.367 |
| ('native15-real__arima__C0_cgm_only', 30, 'aci', 'low')                                |      0.936 |  70.387 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr', 'all')                                |      0.917 |  66.823 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr', 'low')                                |      0.929 |  64.967 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr_pooled', 'all')                         |      0.904 |  63.368 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr_pooled', 'low')                         |      0.916 |  64.651 |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_cqr', 'all')                       |      0.917 |  68.831 |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_cqr', 'low')                       |      0.929 |  65.227 |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_pooled', 'all')                    |      0.905 |  63.88  |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_pooled', 'low')                    |      0.938 |  69.789 |
| ('native15-real__arima__C0_cgm_only', 30, 'raw', 'all')                                |      0.922 |  69.786 |
| ('native15-real__arima__C0_cgm_only', 30, 'raw', 'low')                                |      0.94  |  71.069 |
| ('native15-real__arima__C0_cgm_only', 60, 'aci', 'all')                                |      0.919 | 124.369 |
| ('native15-real__arima__C0_cgm_only', 60, 'aci', 'low')                                |      0.919 | 126.662 |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr', 'all')                                |      0.913 | 123.005 |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr', 'low')                                |      0.924 | 123.87  |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr_pooled', 'all')                         |      0.909 | 118.74  |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr_pooled', 'low')                         |      0.909 | 121.702 |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_cqr', 'all')                       |      0.914 | 122.699 |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_cqr', 'low')                       |      0.926 | 124.63  |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_pooled', 'all')                    |      0.915 | 120.016 |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_pooled', 'low')                    |      0.952 | 136.119 |
| ('native15-real__arima__C0_cgm_only', 60, 'raw', 'all')                                |      0.921 | 125.048 |
| ('native15-real__arima__C0_cgm_only', 60, 'raw', 'low')                                |      0.925 | 128.009 |
| ('native15-real__arima__C0_cgm_only', 120, 'aci', 'all')                               |      0.914 | 197.883 |
| ('native15-real__arima__C0_cgm_only', 120, 'aci', 'low')                               |      0.916 | 203.894 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr', 'all')                               |      0.906 | 193.963 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr', 'low')                               |      0.906 | 195.071 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr_pooled', 'all')                        |      0.902 | 188.572 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr_pooled', 'low')                        |      0.907 | 195.552 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_cqr', 'all')                      |      0.907 | 199.468 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_cqr', 'low')                      |      0.906 | 195.545 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_pooled', 'all')                   |      0.907 | 188.845 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_pooled', 'low')                   |      0.928 | 212.289 |
| ('native15-real__arima__C0_cgm_only', 120, 'raw', 'all')                               |      0.914 | 198.346 |
| ('native15-real__arima__C0_cgm_only', 120, 'raw', 'low')                               |      0.916 | 205.325 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'aci', 'all')                             |      0.881 |  57.869 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'aci', 'low')                             |      0.886 |  47.953 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr', 'all')                             |      0.892 |  62.847 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr', 'low')                             |      0.881 |  51.714 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr_pooled', 'all')                      |      0.895 |  59.413 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr_pooled', 'low')                      |      0.908 |  49.706 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'all')                    |      0.896 |  64.211 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'low')                    |      0.881 |  51.757 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_pooled', 'all')                 |      0.896 |  59.084 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_pooled', 'low')                 |      0.94  |  53.897 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'raw', 'all')                             |      0.874 |  55.316 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'raw', 'low')                             |      0.883 |  45.61  |
| ('native15-real__chronos2__C0_cgm_only', 60, 'aci', 'all')                             |      0.878 |  99.535 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'aci', 'low')                             |      0.867 |  81.52  |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr', 'all')                             |      0.912 | 111.023 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr', 'low')                             |      0.903 |  89.963 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr_pooled', 'all')                      |      0.906 | 106.137 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr_pooled', 'low')                      |      0.894 |  88.299 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'all')                    |      0.907 | 110.854 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'low')                    |      0.903 |  90.085 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_pooled', 'all')                 |      0.903 | 106.496 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_pooled', 'low')                 |      0.926 |  99.198 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'raw', 'all')                             |      0.869 |  95.774 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'raw', 'low')                             |      0.858 |  77.935 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'aci', 'all')                            |      0.875 | 153.925 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'aci', 'low')                            |      0.88  | 136.938 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr', 'all')                            |      0.898 | 165.322 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr', 'low')                            |      0.898 | 143.87  |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr_pooled', 'all')                     |      0.88  | 155.463 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr_pooled', 'low')                     |      0.887 | 138.264 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'all')                   |      0.903 | 169.848 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'low')                   |      0.896 | 143.747 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_pooled', 'all')                |      0.885 | 156.086 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_pooled', 'low')                |      0.906 | 143.462 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'raw', 'all')                            |      0.867 | 150.358 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'raw', 'low')                            |      0.871 | 133.159 |
| ('native15-real__chronos2__C2_physio_past', 30, 'aci', 'all')                          |      0.891 |  58.059 |
| ('native15-real__chronos2__C2_physio_past', 30, 'aci', 'low')                          |      0.893 |  47.548 |
| ('native15-real__chronos2__C2_physio_past', 30, 'cqr', 'all')                          |      0.9   |  63.35  |
| ('native15-real__chronos2__C2_physio_past', 30, 'cqr', 'low')                          |      0.908 |  51.672 |
| ('native15-real__chronos2__C2_physio_past', 30, 'cqr_pooled', 'all')                   |      0.904 |  60.471 |
| ('native15-real__chronos2__C2_physio_past', 30, 'cqr_pooled', 'low')                   |      0.902 |  49.725 |
| ('native15-real__chronos2__C2_physio_past', 30, 'mondrian_cqr', 'all')                 |      0.905 |  65.788 |
| ('native15-real__chronos2__C2_physio_past', 30, 'mondrian_cqr', 'low')                 |      0.908 |  51.813 |
| ('native15-real__chronos2__C2_physio_past', 30, 'mondrian_pooled', 'all')              |      0.908 |  60.578 |
| ('native15-real__chronos2__C2_physio_past', 30, 'mondrian_pooled', 'low')              |      0.923 |  52.557 |
| ('native15-real__chronos2__C2_physio_past', 30, 'raw', 'all')                          |      0.883 |  56.373 |
| ('native15-real__chronos2__C2_physio_past', 30, 'raw', 'low')                          |      0.882 |  45.627 |
| ('native15-real__chronos2__C2_physio_past', 60, 'aci', 'all')                          |      0.885 |  99.169 |
| ('native15-real__chronos2__C2_physio_past', 60, 'aci', 'low')                          |      0.882 |  80.449 |
| ('native15-real__chronos2__C2_physio_past', 60, 'cqr', 'all')                          |      0.919 | 111.002 |
| ('native15-real__chronos2__C2_physio_past', 60, 'cqr', 'low')                          |      0.91  |  91.833 |
| ('native15-real__chronos2__C2_physio_past', 60, 'cqr_pooled', 'all')                   |      0.915 | 106.905 |
| ('native15-real__chronos2__C2_physio_past', 60, 'cqr_pooled', 'low')                   |      0.902 |  87.767 |
| ('native15-real__chronos2__C2_physio_past', 60, 'mondrian_cqr', 'all')                 |      0.92  | 111.842 |
| ('native15-real__chronos2__C2_physio_past', 60, 'mondrian_cqr', 'low')                 |      0.91  |  92.059 |
| ('native15-real__chronos2__C2_physio_past', 60, 'mondrian_pooled', 'all')              |      0.918 | 108.136 |
| ('native15-real__chronos2__C2_physio_past', 60, 'mondrian_pooled', 'low')              |      0.913 |  91.225 |
| ('native15-real__chronos2__C2_physio_past', 60, 'raw', 'all')                          |      0.878 |  96.238 |
| ('native15-real__chronos2__C2_physio_past', 60, 'raw', 'low')                          |      0.865 |  77.1   |
| ('native15-real__chronos2__C2_physio_past', 120, 'aci', 'all')                         |      0.881 | 150.626 |
| ('native15-real__chronos2__C2_physio_past', 120, 'aci', 'low')                         |      0.888 | 133.165 |
| ('native15-real__chronos2__C2_physio_past', 120, 'cqr', 'all')                         |      0.901 | 160.648 |
| ('native15-real__chronos2__C2_physio_past', 120, 'cqr', 'low')                         |      0.895 | 141.369 |
| ('native15-real__chronos2__C2_physio_past', 120, 'cqr_pooled', 'all')                  |      0.894 | 155.797 |
| ('native15-real__chronos2__C2_physio_past', 120, 'cqr_pooled', 'low')                  |      0.904 | 138.423 |
| ('native15-real__chronos2__C2_physio_past', 120, 'mondrian_cqr', 'all')                |      0.907 | 166.678 |
| ('native15-real__chronos2__C2_physio_past', 120, 'mondrian_cqr', 'low')                |      0.888 | 140.968 |
| ('native15-real__chronos2__C2_physio_past', 120, 'mondrian_pooled', 'all')             |      0.897 | 156.401 |
| ('native15-real__chronos2__C2_physio_past', 120, 'mondrian_pooled', 'low')             |      0.904 | 136.571 |
| ('native15-real__chronos2__C2_physio_past', 120, 'raw', 'all')                         |      0.875 | 147.351 |
| ('native15-real__chronos2__C2_physio_past', 120, 'raw', 'low')                         |      0.886 | 129.977 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'aci', 'all')                           |      0.897 |  58.591 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'aci', 'low')                           |      0.902 |  49.939 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'cqr', 'all')                           |      0.89  |  62.474 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'cqr', 'low')                           |      0.91  |  51.495 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'cqr_pooled', 'all')                    |      0.899 |  58.484 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'cqr_pooled', 'low')                    |      0.903 |  49.507 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'mondrian_cqr', 'all')                  |      0.894 |  63.979 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'mondrian_cqr', 'low')                  |      0.91  |  51.642 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'mondrian_pooled', 'all')               |      0.901 |  58.734 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'mondrian_pooled', 'low')               |      0.91  |  50.332 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'raw', 'all')                           |      0.893 |  57.057 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'raw', 'low')                           |      0.898 |  48.079 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'aci', 'all')                           |      0.883 |  98.377 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'aci', 'low')                           |      0.885 |  82.319 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'cqr', 'all')                           |      0.913 | 109.584 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'cqr', 'low')                           |      0.891 |  92.392 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'cqr_pooled', 'all')                    |      0.905 | 103.007 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'cqr_pooled', 'low')                    |      0.911 |  86.96  |
| ('native15-real__chronos2__C3_physio_tod', 60, 'mondrian_cqr', 'all')                  |      0.914 | 111.54  |
| ('native15-real__chronos2__C3_physio_tod', 60, 'mondrian_cqr', 'low')                  |      0.891 |  92.638 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'mondrian_pooled', 'all')               |      0.909 | 103.667 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'mondrian_pooled', 'low')               |      0.907 |  86.646 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'raw', 'all')                           |      0.87  |  95.297 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'raw', 'low')                           |      0.851 |  79.249 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'aci', 'all')                          |      0.875 | 149.088 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'aci', 'low')                          |      0.877 | 136.99  |
| ('native15-real__chronos2__C3_physio_tod', 120, 'cqr', 'all')                          |      0.89  | 160.406 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'cqr', 'low')                          |      0.897 | 144.286 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'cqr_pooled', 'all')                   |      0.891 | 155.764 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'cqr_pooled', 'low')                   |      0.902 | 143.252 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'mondrian_cqr', 'all')                 |      0.901 | 166.797 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'mondrian_cqr', 'low')                 |      0.896 | 143.916 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'mondrian_pooled', 'all')              |      0.889 | 155.631 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'mondrian_pooled', 'low')              |      0.901 | 140.581 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'raw', 'all')                          |      0.867 | 144.665 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'raw', 'low')                          |      0.875 | 132.153 |
| ('native15-real__chronos2__C4_announced', 30, 'aci', 'all')                            |      0.895 |  58.922 |
| ('native15-real__chronos2__C4_announced', 30, 'aci', 'low')                            |      0.899 |  50.304 |
| ('native15-real__chronos2__C4_announced', 30, 'cqr', 'all')                            |      0.898 |  63.927 |
| ('native15-real__chronos2__C4_announced', 30, 'cqr', 'low')                            |      0.914 |  53.245 |
| ('native15-real__chronos2__C4_announced', 30, 'cqr_pooled', 'all')                     |      0.901 |  58.8   |
| ('native15-real__chronos2__C4_announced', 30, 'cqr_pooled', 'low')                     |      0.905 |  49.798 |
| ('native15-real__chronos2__C4_announced', 30, 'mondrian_cqr', 'all')                   |      0.902 |  64.762 |
| ('native15-real__chronos2__C4_announced', 30, 'mondrian_cqr', 'low')                   |      0.916 |  53.388 |
| ('native15-real__chronos2__C4_announced', 30, 'mondrian_pooled', 'all')                |      0.901 |  58.958 |
| ('native15-real__chronos2__C4_announced', 30, 'mondrian_pooled', 'low')                |      0.905 |  49.703 |
| ('native15-real__chronos2__C4_announced', 30, 'raw', 'all')                            |      0.888 |  57.479 |
| ('native15-real__chronos2__C4_announced', 30, 'raw', 'low')                            |      0.895 |  48.477 |
| ('native15-real__chronos2__C4_announced', 60, 'aci', 'all')                            |      0.889 |  98.399 |
| ('native15-real__chronos2__C4_announced', 60, 'aci', 'low')                            |      0.897 |  82.091 |
| ('native15-real__chronos2__C4_announced', 60, 'cqr', 'all')                            |      0.908 | 110.116 |
| ('native15-real__chronos2__C4_announced', 60, 'cqr', 'low')                            |      0.892 |  92.229 |
| ('native15-real__chronos2__C4_announced', 60, 'cqr_pooled', 'all')                     |      0.906 | 103.414 |
| ('native15-real__chronos2__C4_announced', 60, 'cqr_pooled', 'low')                     |      0.914 |  86.843 |
| ('native15-real__chronos2__C4_announced', 60, 'mondrian_cqr', 'all')                   |      0.909 | 111.431 |
| ('native15-real__chronos2__C4_announced', 60, 'mondrian_cqr', 'low')                   |      0.892 |  92.345 |
| ('native15-real__chronos2__C4_announced', 60, 'mondrian_pooled', 'all')                |      0.907 | 103.898 |
| ('native15-real__chronos2__C4_announced', 60, 'mondrian_pooled', 'low')                |      0.914 |  85.31  |
| ('native15-real__chronos2__C4_announced', 60, 'raw', 'all')                            |      0.879 |  95.85  |
| ('native15-real__chronos2__C4_announced', 60, 'raw', 'low')                            |      0.865 |  79.279 |
| ('native15-real__chronos2__C4_announced', 120, 'aci', 'all')                           |      0.875 | 149.161 |
| ('native15-real__chronos2__C4_announced', 120, 'aci', 'low')                           |      0.875 | 136.618 |
| ('native15-real__chronos2__C4_announced', 120, 'cqr', 'all')                           |      0.891 | 160.663 |
| ('native15-real__chronos2__C4_announced', 120, 'cqr', 'low')                           |      0.894 | 144.697 |
| ('native15-real__chronos2__C4_announced', 120, 'cqr_pooled', 'all')                    |      0.889 | 153.521 |
| ('native15-real__chronos2__C4_announced', 120, 'cqr_pooled', 'low')                    |      0.899 | 140.608 |
| ('native15-real__chronos2__C4_announced', 120, 'mondrian_cqr', 'all')                  |      0.903 | 167.46  |
| ('native15-real__chronos2__C4_announced', 120, 'mondrian_cqr', 'low')                  |      0.889 | 144.082 |
| ('native15-real__chronos2__C4_announced', 120, 'mondrian_pooled', 'all')               |      0.889 | 153.778 |
| ('native15-real__chronos2__C4_announced', 120, 'mondrian_pooled', 'low')               |      0.873 | 135.188 |
| ('native15-real__chronos2__C4_announced', 120, 'raw', 'all')                           |      0.869 | 145.174 |
| ('native15-real__chronos2__C4_announced', 120, 'raw', 'low')                           |      0.873 | 132.261 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'aci', 'all')                       |      0.877 |  54.845 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'aci', 'low')                       |      0.822 |  43.056 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr', 'all')                       |      0.899 |  59.484 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr', 'low')                       |      0.858 |  46.323 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr_pooled', 'all')                |      0.886 |  56.201 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr_pooled', 'low')                |      0.859 |  43.721 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_cqr', 'all')              |      0.899 |  60.509 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_cqr', 'low')              |      0.858 |  46.477 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_pooled', 'all')           |      0.902 |  57.621 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_pooled', 'low')           |      0.908 |  48.289 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'raw', 'all')                       |      0.867 |  52.33  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'raw', 'low')                       |      0.808 |  39.85  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'aci', 'all')                       |      0.885 |  95.286 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'aci', 'low')                       |      0.872 |  74.081 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr', 'all')                       |      0.909 | 105.661 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr', 'low')                       |      0.895 |  84.873 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr_pooled', 'all')                |      0.897 |  98.298 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr_pooled', 'low')                |      0.893 |  77.202 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_cqr', 'all')              |      0.909 | 106.844 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_cqr', 'low')              |      0.895 |  85.21  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_pooled', 'all')           |      0.901 |  98.636 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_pooled', 'low')           |      0.908 |  80.094 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'raw', 'all')                       |      0.877 |  92.387 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'raw', 'low')                       |      0.852 |  71.292 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'aci', 'all')                      |      0.89  | 145.305 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'aci', 'low')                      |      0.897 | 126.014 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr', 'all')                      |      0.906 | 159.657 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr', 'low')                      |      0.917 | 139.513 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr_pooled', 'all')               |      0.896 | 147.333 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr_pooled', 'low')               |      0.911 | 128.049 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_cqr', 'all')             |      0.915 | 164.138 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_cqr', 'low')             |      0.917 | 139.513 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_pooled', 'all')          |      0.892 | 148.661 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_pooled', 'low')          |      0.873 | 121.291 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'raw', 'all')                      |      0.885 | 143.859 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'raw', 'low')                      |      0.895 | 124.575 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'aci', 'all')              |      0.892 |  59.294 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'aci', 'low')              |      0.875 |  50.491 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'cqr', 'all')              |      0.887 |  63.527 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'cqr', 'low')              |      0.907 |  53.225 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'cqr_pooled', 'all')       |      0.893 |  58.818 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'cqr_pooled', 'low')       |      0.886 |  49.815 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'mondrian_cqr', 'all')     |      0.889 |  64.336 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'mondrian_cqr', 'low')     |      0.907 |  53.266 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'mondrian_pooled', 'all')  |      0.898 |  59.453 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'mondrian_pooled', 'low')  |      0.883 |  49.728 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'raw', 'all')              |      0.882 |  57.479 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'raw', 'low')              |      0.869 |  48.477 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'aci', 'all')              |      0.878 |  99.627 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'aci', 'low')              |      0.848 |  83.519 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'cqr', 'all')              |      0.907 | 109.238 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'cqr', 'low')              |      0.884 |  92.432 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'cqr_pooled', 'all')       |      0.899 | 103.301 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'cqr_pooled', 'low')       |      0.888 |  86.73  |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'mondrian_cqr', 'all')     |      0.91  | 111.347 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'mondrian_cqr', 'low')     |      0.884 |  92.504 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'mondrian_pooled', 'all')  |      0.903 | 104.163 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'mondrian_pooled', 'low')  |      0.87  |  84.391 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'raw', 'all')              |      0.869 |  95.85  |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'raw', 'low')              |      0.847 |  79.279 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'aci', 'all')             |      0.874 | 149.14  |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'aci', 'low')             |      0.874 | 136.485 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'cqr', 'all')             |      0.893 | 160.786 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'cqr', 'low')             |      0.893 | 144.973 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'cqr_pooled', 'all')      |      0.887 | 153.09  |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'cqr_pooled', 'low')      |      0.898 | 140.177 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'mondrian_cqr', 'all')    |      0.902 | 167.374 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'mondrian_cqr', 'low')    |      0.886 | 144.37  |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'mondrian_pooled', 'all') |      0.887 | 152.783 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'mondrian_pooled', 'low') |      0.874 | 133.452 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'raw', 'all')             |      0.869 | 145.174 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'raw', 'low')             |      0.868 | 132.261 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'aci', 'all')                                 |      0.876 |  55.758 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'aci', 'low')                                 |      0.882 |  49.477 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr', 'all')                                 |      0.897 |  65.452 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr', 'low')                                 |      0.91  |  58.436 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr_pooled', 'all')                          |      0.91  |  62.2   |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr_pooled', 'low')                          |      0.944 |  56.471 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'all')                        |      0.899 |  66.826 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'low')                        |      0.912 |  58.689 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_pooled', 'all')                     |      0.909 |  62.697 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_pooled', 'low')                     |      0.935 |  54.158 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'raw', 'all')                                 |      0.863 |  53.891 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'raw', 'low')                                 |      0.876 |  48.162 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'aci', 'all')                                 |      0.865 | 102.111 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'aci', 'low')                                 |      0.84  |  95.788 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr', 'all')                                 |      0.914 | 120.319 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr', 'low')                                 |      0.915 | 115.018 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr_pooled', 'all')                          |      0.903 | 113.056 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr_pooled', 'low')                          |      0.937 | 107.257 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'all')                        |      0.918 | 122.739 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'low')                        |      0.917 | 115.089 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_pooled', 'all')                     |      0.911 | 115.25  |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_pooled', 'low')                     |      0.927 | 102.247 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'raw', 'all')                                 |      0.852 |  98.193 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'raw', 'low')                                 |      0.832 |  92.394 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'aci', 'all')                                |      0.854 | 155.01  |
| ('native15-real__lgbm__C0_cgm_only', 120, 'aci', 'low')                                |      0.842 | 144.718 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr', 'all')                                |      0.911 | 176.777 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr', 'low')                                |      0.917 | 163.678 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr_pooled', 'all')                         |      0.906 | 172.612 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr_pooled', 'low')                         |      0.934 | 162.413 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'all')                       |      0.918 | 183.07  |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'low')                       |      0.917 | 163.541 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_pooled', 'all')                    |      0.895 | 171.544 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_pooled', 'low')                    |      0.886 | 151.868 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'raw', 'all')                                |      0.841 | 150.783 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'raw', 'low')                                |      0.815 | 140.584 |
| ('native15-real__lgbm__C2_physio_past', 30, 'aci', 'all')                              |      0.881 |  54.977 |
| ('native15-real__lgbm__C2_physio_past', 30, 'aci', 'low')                              |      0.877 |  45.359 |
| ('native15-real__lgbm__C2_physio_past', 30, 'cqr', 'all')                              |      0.9   |  63.339 |
| ('native15-real__lgbm__C2_physio_past', 30, 'cqr', 'low')                              |      0.897 |  52.545 |
| ('native15-real__lgbm__C2_physio_past', 30, 'cqr_pooled', 'all')                       |      0.911 |  60.754 |
| ('native15-real__lgbm__C2_physio_past', 30, 'cqr_pooled', 'low')                       |      0.942 |  51.94  |
| ('native15-real__lgbm__C2_physio_past', 30, 'mondrian_cqr', 'all')                     |      0.906 |  65.84  |
| ('native15-real__lgbm__C2_physio_past', 30, 'mondrian_cqr', 'low')                     |      0.897 |  52.674 |
| ('native15-real__lgbm__C2_physio_past', 30, 'mondrian_pooled', 'all')                  |      0.907 |  61.552 |
| ('native15-real__lgbm__C2_physio_past', 30, 'mondrian_pooled', 'low')                  |      0.935 |  49.528 |
| ('native15-real__lgbm__C2_physio_past', 30, 'raw', 'all')                              |      0.869 |  53.259 |
| ('native15-real__lgbm__C2_physio_past', 30, 'raw', 'low')                              |      0.871 |  44.445 |
| ('native15-real__lgbm__C2_physio_past', 60, 'aci', 'all')                              |      0.864 |  99.219 |
| ('native15-real__lgbm__C2_physio_past', 60, 'aci', 'low')                              |      0.865 |  91.736 |
| ('native15-real__lgbm__C2_physio_past', 60, 'cqr', 'all')                              |      0.909 | 116.551 |
| ('native15-real__lgbm__C2_physio_past', 60, 'cqr', 'low')                              |      0.913 | 108.256 |
| ('native15-real__lgbm__C2_physio_past', 60, 'cqr_pooled', 'all')                       |      0.91  | 109.922 |
| ('native15-real__lgbm__C2_physio_past', 60, 'cqr_pooled', 'low')                       |      0.93  | 102.423 |
| ('native15-real__lgbm__C2_physio_past', 60, 'mondrian_cqr', 'all')                     |      0.909 | 118.085 |
| ('native15-real__lgbm__C2_physio_past', 60, 'mondrian_cqr', 'low')                     |      0.913 | 108.256 |
| ('native15-real__lgbm__C2_physio_past', 60, 'mondrian_pooled', 'all')                  |      0.906 | 110.109 |
| ('native15-real__lgbm__C2_physio_past', 60, 'mondrian_pooled', 'low')                  |      0.908 |  96.585 |
| ('native15-real__lgbm__C2_physio_past', 60, 'raw', 'all')                              |      0.852 |  95.407 |
| ('native15-real__lgbm__C2_physio_past', 60, 'raw', 'low')                              |      0.851 |  87.908 |
| ('native15-real__lgbm__C2_physio_past', 120, 'aci', 'all')                             |      0.849 | 151.372 |
| ('native15-real__lgbm__C2_physio_past', 120, 'aci', 'low')                             |      0.847 | 143.045 |
| ('native15-real__lgbm__C2_physio_past', 120, 'cqr', 'all')                             |      0.897 | 173.58  |
| ('native15-real__lgbm__C2_physio_past', 120, 'cqr', 'low')                             |      0.893 | 161.389 |
| ('native15-real__lgbm__C2_physio_past', 120, 'cqr_pooled', 'all')                      |      0.899 | 169.572 |
| ('native15-real__lgbm__C2_physio_past', 120, 'cqr_pooled', 'low')                      |      0.946 | 161.034 |
| ('native15-real__lgbm__C2_physio_past', 120, 'mondrian_cqr', 'all')                    |      0.901 | 176.78  |
| ('native15-real__lgbm__C2_physio_past', 120, 'mondrian_cqr', 'low')                    |      0.89  | 160.827 |
| ('native15-real__lgbm__C2_physio_past', 120, 'mondrian_pooled', 'all')                 |      0.894 | 169.264 |
| ('native15-real__lgbm__C2_physio_past', 120, 'mondrian_pooled', 'low')                 |      0.905 | 154.83  |
| ('native15-real__lgbm__C2_physio_past', 120, 'raw', 'all')                             |      0.833 | 145.361 |
| ('native15-real__lgbm__C2_physio_past', 120, 'raw', 'low')                             |      0.821 | 136.823 |
| ('native15-real__lgbm__C4_announced', 30, 'aci', 'all')                                |      0.869 |  53.701 |
| ('native15-real__lgbm__C4_announced', 30, 'aci', 'low')                                |      0.876 |  44.127 |
| ('native15-real__lgbm__C4_announced', 30, 'cqr', 'all')                                |      0.91  |  63.729 |
| ('native15-real__lgbm__C4_announced', 30, 'cqr', 'low')                                |      0.915 |  52.162 |
| ('native15-real__lgbm__C4_announced', 30, 'cqr_pooled', 'all')                         |      0.911 |  60.408 |
| ('native15-real__lgbm__C4_announced', 30, 'cqr_pooled', 'low')                         |      0.937 |  51.442 |
| ('native15-real__lgbm__C4_announced', 30, 'mondrian_cqr', 'all')                       |      0.91  |  64.824 |
| ('native15-real__lgbm__C4_announced', 30, 'mondrian_cqr', 'low')                       |      0.917 |  52.305 |
| ('native15-real__lgbm__C4_announced', 30, 'mondrian_pooled', 'all')                    |      0.911 |  60.877 |
| ('native15-real__lgbm__C4_announced', 30, 'mondrian_pooled', 'low')                    |      0.937 |  50.611 |
| ('native15-real__lgbm__C4_announced', 30, 'raw', 'all')                                |      0.852 |  51.333 |
| ('native15-real__lgbm__C4_announced', 30, 'raw', 'low')                                |      0.86  |  42.367 |
| ('native15-real__lgbm__C4_announced', 60, 'aci', 'all')                                |      0.856 |  94.526 |
| ('native15-real__lgbm__C4_announced', 60, 'aci', 'low')                                |      0.851 |  82.701 |
| ('native15-real__lgbm__C4_announced', 60, 'cqr', 'all')                                |      0.92  | 114.453 |
| ('native15-real__lgbm__C4_announced', 60, 'cqr', 'low')                                |      0.938 | 100.273 |
| ('native15-real__lgbm__C4_announced', 60, 'cqr_pooled', 'all')                         |      0.911 | 108.509 |
| ('native15-real__lgbm__C4_announced', 60, 'cqr_pooled', 'low')                         |      0.93  |  96.358 |
| ('native15-real__lgbm__C4_announced', 60, 'mondrian_cqr', 'all')                       |      0.92  | 116.134 |
| ('native15-real__lgbm__C4_announced', 60, 'mondrian_cqr', 'low')                       |      0.938 | 100.273 |
| ('native15-real__lgbm__C4_announced', 60, 'mondrian_pooled', 'all')                    |      0.915 | 109.659 |
| ('native15-real__lgbm__C4_announced', 60, 'mondrian_pooled', 'low')                    |      0.914 |  91.874 |
| ('native15-real__lgbm__C4_announced', 60, 'raw', 'all')                                |      0.842 |  90.729 |
| ('native15-real__lgbm__C4_announced', 60, 'raw', 'low')                                |      0.832 |  78.578 |
| ('native15-real__lgbm__C4_announced', 120, 'aci', 'all')                               |      0.834 | 141.588 |
| ('native15-real__lgbm__C4_announced', 120, 'aci', 'low')                               |      0.816 | 127.431 |
| ('native15-real__lgbm__C4_announced', 120, 'cqr', 'all')                               |      0.907 | 171.915 |
| ('native15-real__lgbm__C4_announced', 120, 'cqr', 'low')                               |      0.93  | 154.673 |
| ('native15-real__lgbm__C4_announced', 120, 'cqr_pooled', 'all')                        |      0.909 | 165.907 |
| ('native15-real__lgbm__C4_announced', 120, 'cqr_pooled', 'low')                        |      0.941 | 151.878 |
| ('native15-real__lgbm__C4_announced', 120, 'mondrian_cqr', 'all')                      |      0.915 | 175.551 |
| ('native15-real__lgbm__C4_announced', 120, 'mondrian_cqr', 'low')                      |      0.929 | 154.408 |
| ('native15-real__lgbm__C4_announced', 120, 'mondrian_pooled', 'all')                   |      0.899 | 165.388 |
| ('native15-real__lgbm__C4_announced', 120, 'mondrian_pooled', 'low')                   |      0.903 | 140.858 |
| ('native15-real__lgbm__C4_announced', 120, 'raw', 'all')                               |      0.805 | 134.262 |
| ('native15-real__lgbm__C4_announced', 120, 'raw', 'low')                               |      0.787 | 120.233 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'aci', 'all')                           |      0.83  |  52.775 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'aci', 'low')                           |      0.876 |  54.797 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr', 'all')                           |      0.906 |  68.991 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr', 'low')                           |      0.954 |  70.298 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr_pooled', 'all')                    |      0.9   |  64.685 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr_pooled', 'low')                    |      0.946 |  66.764 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_cqr', 'all')                  |      0.918 |  72.222 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_cqr', 'low')                  |      0.954 |  70.319 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_pooled', 'all')               |      0.9   |  64.829 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_pooled', 'low')               |      0.917 |  58.737 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'raw', 'all')                           |      0.797 |  48.246 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'raw', 'low')                           |      0.846 |  50.326 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'aci', 'all')                           |      0.812 |  91.824 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'aci', 'low')                           |      0.851 |  95.22  |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr', 'all')                           |      0.909 | 122.039 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr', 'low')                           |      0.943 | 122.772 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr_pooled', 'all')                    |      0.898 | 117.767 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr_pooled', 'low')                    |      0.958 | 120.894 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_cqr', 'all')                  |      0.912 | 126.782 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_cqr', 'low')                  |      0.943 | 122.772 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_pooled', 'all')               |      0.901 | 117.226 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_pooled', 'low')               |      0.913 | 106.489 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'raw', 'all')                           |      0.774 |  83.419 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'raw', 'low')                           |      0.815 |  86.546 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'aci', 'all')                          |      0.789 | 132.093 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'aci', 'low')                          |      0.81  | 134.501 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr', 'all')                          |      0.908 | 176.988 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr', 'low')                          |      0.932 | 172.364 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr_pooled', 'all')                   |      0.906 | 173.323 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr_pooled', 'low')                   |      0.961 | 176.754 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_cqr', 'all')                 |      0.913 | 182.246 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_cqr', 'low')                 |      0.932 | 171.582 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_pooled', 'all')              |      0.899 | 171.937 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_pooled', 'low')              |      0.901 | 152.109 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'raw', 'all')                          |      0.721 | 118.653 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'raw', 'low')                          |      0.725 | 122.085 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'aci', 'all')                        |      0.83  |  51.296 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'aci', 'low')                        |      0.895 |  52.77  |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'cqr', 'all')                        |      0.905 |  64.707 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'cqr', 'low')                        |      0.955 |  65.802 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'cqr_pooled', 'all')                 |      0.905 |  62.075 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'cqr_pooled', 'low')                 |      0.961 |  63.217 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'mondrian_cqr', 'all')               |      0.918 |  68.224 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'mondrian_cqr', 'low')               |      0.955 |  65.802 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'mondrian_pooled', 'all')            |      0.906 |  62.679 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'mondrian_pooled', 'low')            |      0.927 |  57.583 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'raw', 'all')                        |      0.782 |  46.908 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'raw', 'low')                        |      0.859 |  48.05  |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'aci', 'all')                        |      0.822 |  89.963 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'aci', 'low')                        |      0.892 |  91.529 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'cqr', 'all')                        |      0.911 | 116.342 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'cqr', 'low')                        |      0.954 | 116.105 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'cqr_pooled', 'all')                 |      0.903 | 112.447 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'cqr_pooled', 'low')                 |      0.959 | 113.613 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'mondrian_cqr', 'all')               |      0.92  | 122.252 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'mondrian_cqr', 'low')               |      0.954 | 116.536 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'mondrian_pooled', 'all')            |      0.904 | 112.418 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'mondrian_pooled', 'low')            |      0.932 | 101.185 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'raw', 'all')                        |      0.785 |  81.439 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'raw', 'low')                        |      0.857 |  82.606 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'aci', 'all')                       |      0.79  | 130.577 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'aci', 'low')                       |      0.854 | 134.012 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'cqr', 'all')                       |      0.898 | 172.937 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'cqr', 'low')                       |      0.929 | 172.089 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'cqr_pooled', 'all')                |      0.901 | 170.362 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'cqr_pooled', 'low')                |      0.941 | 175.441 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'mondrian_cqr', 'all')              |      0.906 | 177.192 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'mondrian_cqr', 'low')              |      0.926 | 170.422 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'mondrian_pooled', 'all')           |      0.901 | 168.621 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'mondrian_pooled', 'low')           |      0.909 | 150.415 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'raw', 'all')                       |      0.724 | 114.914 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'raw', 'low')                       |      0.776 | 119.992 |
| ('native15-real__persistence__C0_cgm_only', 30, 'aci', 'all')                          |      0.922 |  83.325 |
| ('native15-real__persistence__C0_cgm_only', 30, 'aci', 'low')                          |      0.961 |  85.294 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr', 'all')                          |      0.917 |  83.548 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr', 'low')                          |      0.957 |  81.682 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr_pooled', 'all')                   |      0.923 |  84.006 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr_pooled', 'low')                   |      0.957 |  86.32  |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'all')                 |      0.923 |  86.655 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'low')                 |      0.957 |  81.446 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_pooled', 'all')              |      0.925 |  83.707 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_pooled', 'low')              |      0.951 |  72.32  |
| ('native15-real__persistence__C0_cgm_only', 30, 'raw', 'all')                          |      0.923 |  84.006 |
| ('native15-real__persistence__C0_cgm_only', 30, 'raw', 'low')                          |      0.957 |  86.32  |
| ('native15-real__persistence__C0_cgm_only', 60, 'aci', 'all')                          |      0.917 | 138.51  |
| ('native15-real__persistence__C0_cgm_only', 60, 'aci', 'low')                          |      0.944 | 141.714 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr', 'all')                          |      0.911 | 137.832 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr', 'low')                          |      0.939 | 138.447 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr_pooled', 'all')                   |      0.912 | 135.474 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr_pooled', 'low')                   |      0.937 | 139.433 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'all')                 |      0.912 | 140.043 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'low')                 |      0.939 | 139.211 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_pooled', 'all')              |      0.911 | 134.177 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_pooled', 'low')              |      0.935 | 133.433 |
| ('native15-real__persistence__C0_cgm_only', 60, 'raw', 'all')                          |      0.919 | 139.474 |
| ('native15-real__persistence__C0_cgm_only', 60, 'raw', 'low')                          |      0.948 | 143.433 |
| ('native15-real__persistence__C0_cgm_only', 120, 'aci', 'all')                         |      0.914 | 209.835 |
| ('native15-real__persistence__C0_cgm_only', 120, 'aci', 'low')                         |      0.93  | 217.342 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr', 'all')                         |      0.915 | 209.663 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr', 'low')                         |      0.931 | 206.136 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr_pooled', 'all')                  |      0.906 | 203.775 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr_pooled', 'low')                  |      0.927 | 211.865 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'all')                |      0.914 | 209.834 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'low')                |      0.933 | 206.747 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_pooled', 'all')             |      0.914 | 207.213 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_pooled', 'low')             |      0.934 | 221.865 |
| ('native15-real__persistence__C0_cgm_only', 120, 'raw', 'all')                         |      0.915 | 209.775 |
| ('native15-real__persistence__C0_cgm_only', 120, 'raw', 'low')                         |      0.934 | 217.865 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'aci', 'all')                            |      0.889 |  52.287 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'aci', 'low')                            |      0.905 |  45.146 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr', 'all')                            |      0.909 |  61.339 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr', 'low')                            |      0.91  |  51.783 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr_pooled', 'all')                     |      0.909 |  57.408 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr_pooled', 'low')                     |      0.93  |  50.308 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_cqr', 'all')                   |      0.912 |  62.838 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_cqr', 'low')                   |      0.912 |  51.997 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_pooled', 'all')                |      0.911 |  58.042 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_pooled', 'low')                |      0.943 |  54.127 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'raw', 'all')                            |      0.887 |  52.106 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'raw', 'low')                            |      0.905 |  45.006 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'aci', 'all')                            |      0.852 |  86.396 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'aci', 'low')                            |      0.86  |  76.769 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr', 'all')                            |      0.917 | 110.923 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr', 'low')                            |      0.907 | 100.067 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr_pooled', 'all')                     |      0.903 | 105.007 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr_pooled', 'low')                     |      0.907 |  95.516 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_cqr', 'all')                   |      0.917 | 112.442 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_cqr', 'low')                   |      0.909 | 100.743 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_pooled', 'all')                |      0.901 | 105.332 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_pooled', 'low')                |      0.907 |  96.044 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'raw', 'all')                            |      0.849 |  85.499 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'raw', 'low')                            |      0.856 |  76.008 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'aci', 'all')                           |      0.835 | 129.609 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'aci', 'low')                           |      0.844 | 118.937 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr', 'all')                           |      0.913 | 169.216 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr', 'low')                           |      0.905 | 155.978 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr_pooled', 'all')                    |      0.896 | 157.653 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr_pooled', 'low')                    |      0.888 | 147.032 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_cqr', 'all')                  |      0.914 | 172.791 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_cqr', 'low')                  |      0.909 | 156.395 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_pooled', 'all')               |      0.893 | 156.727 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_pooled', 'low')               |      0.896 | 154.451 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'raw', 'all')                           |      0.833 | 128.327 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'raw', 'low')                           |      0.844 | 117.706 |

## Hypoglycemia onset risk
|   auroc |   auprc |   brier |   ece |   prevalence | run                                                 |   window_min | recalibrated   |
|--------:|--------:|--------:|------:|-------------:|:----------------------------------------------------|-------------:|:---------------|
|   0.851 |   0.186 |   0.045 | 0.006 |        0.053 | native15-real__arima__C0_cgm_only                   |           60 | True           |
|   0.853 |   0.187 |   0.045 | 0.005 |        0.053 | native15-real__chronos2__C0_cgm_only                |           60 | True           |
|   0.861 |   0.194 |   0.044 | 0.001 |        0.053 | native15-real__chronos2__C2_physio_past             |           60 | True           |
|   0.861 |   0.196 |   0.044 | 0.002 |        0.053 | native15-real__chronos2__C3_physio_tod              |           60 | True           |
|   0.858 |   0.194 |   0.044 | 0.001 |        0.053 | native15-real__chronos2__C4_announced               |           60 | True           |
|   0.861 |   0.183 |   0.044 | 0.007 |        0.053 | native15-real__chronos2_ctx7d__C0_cgm_only          |           60 | True           |
|   0.858 |   0.198 |   0.044 | 0.003 |        0.053 | native15-real__chronos2_physio_hybrid__C4_announced |           60 | True           |
|   0.859 |   0.192 |   0.044 | 0.002 |        0.053 | native15-real__lgbm__C0_cgm_only                    |           60 | True           |
|   0.853 |   0.184 |   0.045 | 0.002 |        0.053 | native15-real__lgbm__C2_physio_past                 |           60 | True           |
|   0.852 |   0.182 |   0.045 | 0.003 |        0.053 | native15-real__lgbm__C4_announced                   |           60 | True           |
|   0.854 |   0.177 |   0.045 | 0.01  |        0.053 | native15-real__lgbm_local__C0_cgm_only              |           60 | True           |
|   0.845 |   0.172 |   0.045 | 0.011 |        0.053 | native15-real__lgbm_local__C2_physio_past           |           60 | True           |
|   0.826 |   0.165 |   0.046 | 0.005 |        0.053 | native15-real__persistence__C0_cgm_only             |           60 | True           |
|   0.864 |   0.186 |   0.045 | 0.005 |        0.053 | native15-real__timesfm25__C0_cgm_only               |           60 | True           |

## Alarms (event level)
| run                                                 |   sensitivity |   false_alarms_per_day |   median_lead_min |
|:----------------------------------------------------|--------------:|-----------------------:|------------------:|
| native15-real__arima__C0_cgm_only                   |          0.75 |                   4.21 |             33.07 |
| native15-real__chronos2__C0_cgm_only                |          0.8  |                   5.06 |             34.77 |
| native15-real__chronos2__C2_physio_past             |          0.86 |                   4.92 |             34.57 |
| native15-real__chronos2__C3_physio_tod              |          0.84 |                   4.66 |             33.59 |
| native15-real__chronos2__C4_announced               |          0.85 |                   4.59 |             34.57 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |          0.79 |                   3.98 |             33.07 |
| native15-real__chronos2_physio_hybrid__C4_announced |          0.88 |                   5.66 |             34.57 |
| native15-real__lgbm__C0_cgm_only                    |          0.85 |                   6.54 |             34.57 |
| native15-real__lgbm__C2_physio_past                 |          0.8  |                   4.94 |             33.41 |
| native15-real__lgbm__C4_announced                   |          0.89 |                   6.8  |             34.89 |
| native15-real__lgbm_local__C0_cgm_only              |          0.87 |                   5.23 |             34.57 |
| native15-real__lgbm_local__C2_physio_past           |          0.85 |                   4.96 |             34.24 |
| native15-real__persistence__C0_cgm_only             |          0.77 |                   5.01 |             33.07 |
| native15-real__timesfm25__C0_cgm_only               |          0.79 |                   4.57 |             33.07 |

## Error grids (% of points)
| run                                                 |   horizon_min |   clarke_zA |   clarke_zB |   clarke_zC |   clarke_zD |   clarke_zE |   parkes_zA |   parkes_zB |   parkes_zC |   parkes_zD |   parkes_zE |
|:----------------------------------------------------|--------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|
| native15-real__arima__C0_cgm_only                   |            30 |        87.4 |        11.5 |         0.1 |         1   |         0   |        89.6 |         9.9 |         0.5 |         0   |           0 |
| native15-real__arima__C0_cgm_only                   |            60 |        68.5 |        26.3 |         0.6 |         4.2 |         0.4 |        73.1 |        23.4 |         3.3 |         0.2 |           0 |
| native15-real__arima__C0_cgm_only                   |           120 |        48.9 |        40.6 |         2.9 |         6.6 |         1.1 |        52.3 |        38   |         8.6 |         1.1 |           0 |
| native15-real__chronos2__C0_cgm_only                |            30 |        86.5 |        12.6 |         0   |         1   |         0   |        88.9 |        10.5 |         0.6 |         0   |           0 |
| native15-real__chronos2__C0_cgm_only                |            60 |        68.6 |        26.6 |         0.4 |         4.1 |         0.3 |        72.6 |        24   |         3.2 |         0.2 |           0 |
| native15-real__chronos2__C0_cgm_only                |           120 |        50.7 |        39.3 |         1.8 |         7.3 |         0.9 |        54.3 |        36.3 |         8.3 |         1.1 |           0 |
| native15-real__chronos2__C2_physio_past             |            30 |        86.6 |        12.1 |         0   |         1.3 |         0   |        89.3 |        10.1 |         0.6 |         0   |           0 |
| native15-real__chronos2__C2_physio_past             |            60 |        69   |        26.1 |         0.3 |         4.3 |         0.2 |        72.7 |        23.9 |         3.1 |         0.2 |           0 |
| native15-real__chronos2__C2_physio_past             |           120 |        49.2 |        40.3 |         1.8 |         8.1 |         0.6 |        51.9 |        37.8 |         9.4 |         0.9 |           0 |
| native15-real__chronos2__C3_physio_tod              |            30 |        87   |        11.8 |         0   |         1.2 |         0   |        88.7 |        10.9 |         0.5 |         0   |           0 |
| native15-real__chronos2__C3_physio_tod              |            60 |        69.2 |        25.8 |         0.3 |         4.4 |         0.2 |        72.6 |        24   |         3.2 |         0.2 |           0 |
| native15-real__chronos2__C3_physio_tod              |           120 |        49.3 |        40   |         1.7 |         8.6 |         0.4 |        51.7 |        37.9 |         9.7 |         0.7 |           0 |
| native15-real__chronos2__C4_announced               |            30 |        87   |        11.8 |         0   |         1.3 |         0   |        89.1 |        10.5 |         0.5 |         0   |           0 |
| native15-real__chronos2__C4_announced               |            60 |        69.8 |        25.3 |         0.3 |         4.3 |         0.2 |        72.6 |        24.1 |         3.2 |         0.2 |           0 |
| native15-real__chronos2__C4_announced               |           120 |        49.5 |        40.1 |         1.5 |         8.5 |         0.4 |        52   |        37.9 |         9.4 |         0.7 |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |            30 |        87   |        11.8 |         0   |         1.2 |         0   |        89.4 |        10.1 |         0.5 |         0   |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |            60 |        70.6 |        24.8 |         0.3 |         4.1 |         0.2 |        73.6 |        23.4 |         2.7 |         0.2 |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |           120 |        52.3 |        37.5 |         1.4 |         8.2 |         0.6 |        55   |        35.9 |         8.2 |         0.9 |           0 |
| native15-real__chronos2_physio_hybrid__C4_announced |            30 |        86.6 |        11.9 |         0   |         1.5 |         0   |        89.4 |        10.2 |         0.4 |         0   |           0 |
| native15-real__chronos2_physio_hybrid__C4_announced |            60 |        68.7 |        25.9 |         0.3 |         4.8 |         0.2 |        73.4 |        23.1 |         3.3 |         0.2 |           0 |
| native15-real__chronos2_physio_hybrid__C4_announced |           120 |        49.1 |        40.2 |         1.6 |         8.8 |         0.3 |        51.5 |        38.1 |         9.6 |         0.8 |           0 |
| native15-real__lgbm__C0_cgm_only                    |            30 |        87.7 |        10.6 |         0.1 |         1.7 |         0   |        89.5 |        10   |         0.5 |         0   |           0 |
| native15-real__lgbm__C0_cgm_only                    |            60 |        69.1 |        23.9 |         0.3 |         6.5 |         0.1 |        72.5 |        23.9 |         3.4 |         0.2 |           0 |
| native15-real__lgbm__C0_cgm_only                    |           120 |        47   |        39.8 |         0.9 |        11.9 |         0.4 |        49   |        38.7 |        11.4 |         0.9 |           0 |
| native15-real__lgbm__C2_physio_past                 |            30 |        87.1 |        11.1 |         0.1 |         1.7 |         0   |        89.6 |         9.8 |         0.6 |         0   |           0 |
| native15-real__lgbm__C2_physio_past                 |            60 |        69.3 |        23.3 |         0.3 |         7   |         0.1 |        72.7 |        23   |         4.1 |         0.2 |           0 |
| native15-real__lgbm__C2_physio_past                 |           120 |        46.6 |        40.5 |         0.8 |        11.8 |         0.3 |        48.5 |        39.9 |        10.7 |         0.8 |           0 |
| native15-real__lgbm__C4_announced                   |            30 |        87.4 |        11   |         0.1 |         1.5 |         0   |        89.5 |         9.9 |         0.6 |         0   |           0 |
| native15-real__lgbm__C4_announced                   |            60 |        68.7 |        23.5 |         0.5 |         7.2 |         0.1 |        71.6 |        24.3 |         3.9 |         0.2 |           0 |
| native15-real__lgbm__C4_announced                   |           120 |        45.4 |        41.7 |         0.8 |        11.7 |         0.4 |        47.9 |        40.8 |        10.3 |         1   |           0 |
| native15-real__lgbm_local__C0_cgm_only              |            30 |        84.9 |        12.9 |         0   |         2.2 |         0   |        87.7 |        11.5 |         0.8 |         0   |           0 |
| native15-real__lgbm_local__C0_cgm_only              |            60 |        65.3 |        27.8 |         0.4 |         6.4 |         0.1 |        68.3 |        26.9 |         4.6 |         0.2 |           0 |
| native15-real__lgbm_local__C0_cgm_only              |           120 |        45.1 |        41.5 |         1.5 |        11.2 |         0.7 |        46.9 |        39.5 |        11.4 |         2.2 |           0 |
| native15-real__lgbm_local__C2_physio_past           |            30 |        85.8 |        12   |         0   |         2.2 |         0   |        87.9 |        11.4 |         0.7 |         0   |           0 |
| native15-real__lgbm_local__C2_physio_past           |            60 |        66.3 |        26.9 |         0.4 |         6.4 |         0   |        69.4 |        26   |         4.3 |         0.2 |           0 |
| native15-real__lgbm_local__C2_physio_past           |           120 |        47.5 |        40   |         1.3 |        10.3 |         0.9 |        50.1 |        37.4 |        10.7 |         1.9 |           0 |
| native15-real__persistence__C0_cgm_only             |            30 |        82.2 |        16.3 |         0   |         1.5 |         0   |        84.2 |        15.1 |         0.7 |         0   |           0 |
| native15-real__persistence__C0_cgm_only             |            60 |        65.7 |        28.9 |         0.7 |         4.2 |         0.4 |        67.1 |        29.1 |         3.6 |         0.2 |           0 |
| native15-real__persistence__C0_cgm_only             |           120 |        48.2 |        40.7 |         3   |         6.5 |         1.6 |        51.1 |        37.9 |         9.5 |         1.5 |           0 |
| native15-real__timesfm25__C0_cgm_only               |            30 |        87.7 |        10.9 |         0   |         1.4 |         0   |        89.9 |         9.7 |         0.5 |         0   |           0 |
| native15-real__timesfm25__C0_cgm_only               |            60 |        69.9 |        25.1 |         0.3 |         4.3 |         0.3 |        73.4 |        23.4 |         3   |         0.2 |           0 |
| native15-real__timesfm25__C0_cgm_only               |           120 |        51.8 |        38.4 |         1.4 |         7.6 |         0.7 |        53.7 |        36.5 |         8.9 |         0.9 |           0 |

## Runtime
| run                                                 |   ms_per_forecast |
|:----------------------------------------------------|------------------:|
| native15-real__arima__C0_cgm_only                   |              4.25 |
| native15-real__chronos2__C0_cgm_only                |             17.47 |
| native15-real__chronos2__C2_physio_past             |            297.91 |
| native15-real__chronos2__C3_physio_tod              |            117.43 |
| native15-real__chronos2__C4_announced               |            474.21 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |             50.87 |
| native15-real__chronos2_physio_hybrid__C4_announced |            418.22 |
| native15-real__lgbm__C0_cgm_only                    |              0.52 |
| native15-real__lgbm__C2_physio_past                 |              1.27 |
| native15-real__lgbm__C4_announced                   |              0.79 |
| native15-real__lgbm_local__C0_cgm_only              |              0.34 |
| native15-real__lgbm_local__C2_physio_past           |              0.35 |
| native15-real__persistence__C0_cgm_only             |              0    |
| native15-real__timesfm25__C0_cgm_only               |             82.03 |
