# Results summary
scoring: real readings, alpha=0.1

## Accuracy (mean over patients)
|                                                              |   rmse |   mae |   mard |   wql |
|:-------------------------------------------------------------|-------:|------:|-------:|------:|
| ('native15-real__arima__C0_cgm_only', 30)                    |  18.95 | 13.22 |   9.88 |  7.38 |
| ('native15-real__arima__C0_cgm_only', 60)                    |  34.53 | 24.8  |  18.65 | 13.4  |
| ('native15-real__arima__C0_cgm_only', 120)                   |  54.59 | 40.73 |  31.65 | 21.2  |
| ('native15-real__chronos2__C0_cgm_only', 30)                 |  19.2  | 13.45 |  10.09 |  7.03 |
| ('native15-real__chronos2__C0_cgm_only', 60)                 |  33.73 | 24.27 |  18.35 | 12.41 |
| ('native15-real__chronos2__C0_cgm_only', 120)                |  51.47 | 38.79 |  30.29 | 19.17 |
| ('native15-real__chronos2__C2_physio_past', 30)              |  19.11 | 13.52 |  10.1  |  6.99 |
| ('native15-real__chronos2__C2_physio_past', 60)              |  33.47 | 24.17 |  18.34 | 12.28 |
| ('native15-real__chronos2__C2_physio_past', 120)             |  50.66 | 38.69 |  30.48 | 18.8  |
| ('native15-real__chronos2__C3_physio_tod', 30)               |  18.98 | 13.56 |  10.15 |  6.97 |
| ('native15-real__chronos2__C3_physio_tod', 60)               |  33.28 | 24.17 |  18.39 | 12.29 |
| ('native15-real__chronos2__C3_physio_tod', 120)              |  50.2  | 38.49 |  30.45 | 18.8  |
| ('native15-real__chronos2__C4_announced', 30)                |  18.97 | 13.56 |  10.15 |  6.97 |
| ('native15-real__chronos2__C4_announced', 60)                |  33.12 | 24.06 |  18.34 | 12.22 |
| ('native15-real__chronos2__C4_announced', 120)               |  50.06 | 38.38 |  30.36 | 18.73 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30)           |  18.59 | 12.95 |   9.8  |  6.71 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60)           |  32.33 | 23.13 |  17.61 | 11.72 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120)          |  48.06 | 36.31 |  28.59 | 17.52 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30)  |  18.98 | 13.65 |  10.28 |  7    |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60)  |  32.96 | 24.15 |  18.79 | 12.22 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120) |  49.93 | 38.35 |  30.61 | 18.7  |
| ('native15-real__lgbm__C0_cgm_only', 30)                     |  18.89 | 13.28 |  10.07 |  6.98 |
| ('native15-real__lgbm__C0_cgm_only', 60)                     |  33.18 | 24.06 |  18.75 | 12.49 |
| ('native15-real__lgbm__C0_cgm_only', 120)                    |  51.16 | 39.61 |  31.7  | 19.51 |
| ('native15-real__lgbm__C2_physio_past', 30)                  |  18.92 | 13.31 |  10.09 |  6.92 |
| ('native15-real__lgbm__C2_physio_past', 60)                  |  33.2  | 24.24 |  19.11 | 12.4  |
| ('native15-real__lgbm__C2_physio_past', 120)                 |  51.24 | 39.72 |  31.7  | 19.59 |
| ('native15-real__lgbm__C4_announced', 30)                    |  18.94 | 13.43 |  10.25 |  6.93 |
| ('native15-real__lgbm__C4_announced', 60)                    |  33.23 | 24.47 |  19.22 | 12.37 |
| ('native15-real__lgbm__C4_announced', 120)                   |  51.71 | 40.15 |  32.2  | 19.48 |
| ('native15-real__lgbm_local__C0_cgm_only', 30)               |  20.08 | 14.46 |  11.03 |  7.68 |
| ('native15-real__lgbm_local__C0_cgm_only', 60)               |  35.11 | 26.09 |  20.51 | 13.75 |
| ('native15-real__lgbm_local__C0_cgm_only', 120)              |  54.26 | 42.65 |  35.77 | 21.81 |
| ('native15-real__lgbm_local__C2_physio_past', 30)            |  19.77 | 14.13 |  10.84 |  7.5  |
| ('native15-real__lgbm_local__C2_physio_past', 60)            |  34.24 | 25.45 |  20.08 | 13.21 |
| ('native15-real__lgbm_local__C2_physio_past', 120)           |  52.75 | 40.84 |  34.1  | 21.07 |
| ('native15-real__persistence__C0_cgm_only', 30)              |  22.5  | 15.97 |  11.8  |  8.66 |
| ('native15-real__persistence__C0_cgm_only', 60)              |  37.66 | 27.4  |  20.49 | 14.51 |
| ('native15-real__persistence__C0_cgm_only', 120)             |  57.06 | 42.83 |  33.07 | 22.14 |

## Accuracy by insulin delivery (CSII vs MDI)
|                                                              |   False |   True |
|:-------------------------------------------------------------|--------:|-------:|
| ('native15-real__arima__C0_cgm_only', 30)                    |   20.02 |  18.05 |
| ('native15-real__arima__C0_cgm_only', 60)                    |   37.3  |  32.18 |
| ('native15-real__arima__C0_cgm_only', 120)                   |   57.24 |  52.36 |
| ('native15-real__chronos2__C0_cgm_only', 30)                 |   20.7  |  17.92 |
| ('native15-real__chronos2__C0_cgm_only', 60)                 |   36.63 |  31.27 |
| ('native15-real__chronos2__C0_cgm_only', 120)                |   53.58 |  49.69 |
| ('native15-real__chronos2__C2_physio_past', 30)              |   20.48 |  17.95 |
| ('native15-real__chronos2__C2_physio_past', 60)              |   36.29 |  31.08 |
| ('native15-real__chronos2__C2_physio_past', 120)             |   52.32 |  49.26 |
| ('native15-real__chronos2__C3_physio_tod', 30)               |   20.2  |  17.95 |
| ('native15-real__chronos2__C3_physio_tod', 60)               |   35.92 |  31.04 |
| ('native15-real__chronos2__C3_physio_tod', 120)              |   51.37 |  49.21 |
| ('native15-real__chronos2__C4_announced', 30)                |   20.2  |  17.92 |
| ('native15-real__chronos2__C4_announced', 60)                |   35.81 |  30.84 |
| ('native15-real__chronos2__C4_announced', 120)               |   51.49 |  48.85 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30)           |   19.97 |  17.41 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60)           |   35.02 |  30.05 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120)          |   49.64 |  46.72 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30)  |   20.15 |  17.98 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60)  |   35.64 |  30.68 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120) |   51.42 |  48.67 |
| ('native15-real__lgbm__C0_cgm_only', 30)                     |   19.82 |  18.1  |
| ('native15-real__lgbm__C0_cgm_only', 60)                     |   35.37 |  31.32 |
| ('native15-real__lgbm__C0_cgm_only', 120)                    |   53.32 |  49.32 |
| ('native15-real__lgbm__C2_physio_past', 30)                  |   19.8  |  18.18 |
| ('native15-real__lgbm__C2_physio_past', 60)                  |   34.72 |  31.92 |
| ('native15-real__lgbm__C2_physio_past', 120)                 |   52.18 |  50.45 |
| ('native15-real__lgbm__C4_announced', 30)                    |   19.86 |  18.16 |
| ('native15-real__lgbm__C4_announced', 60)                    |   34.8  |  31.91 |
| ('native15-real__lgbm__C4_announced', 120)                   |   52.61 |  50.95 |
| ('native15-real__lgbm_local__C0_cgm_only', 30)               |   21.28 |  19.06 |
| ('native15-real__lgbm_local__C0_cgm_only', 60)               |   36.15 |  34.22 |
| ('native15-real__lgbm_local__C0_cgm_only', 120)              |   53.13 |  55.23 |
| ('native15-real__lgbm_local__C2_physio_past', 30)            |   20.95 |  18.76 |
| ('native15-real__lgbm_local__C2_physio_past', 60)            |   35.35 |  33.3  |
| ('native15-real__lgbm_local__C2_physio_past', 120)           |   51.42 |  53.88 |
| ('native15-real__persistence__C0_cgm_only', 30)              |   24.07 |  21.16 |
| ('native15-real__persistence__C0_cgm_only', 60)              |   40.56 |  35.21 |
| ('native15-real__persistence__C0_cgm_only', 120)             |   60.03 |  54.55 |

## 90% interval coverage / width
|                                                                                     |   coverage |   width |
|:------------------------------------------------------------------------------------|-----------:|--------:|
| ('native15-real__arima__C0_cgm_only', 30, 'aci', 'all')                             |      0.924 |  68.088 |
| ('native15-real__arima__C0_cgm_only', 30, 'aci', 'low')                             |      0.936 |  70.387 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr', 'all')                             |      0.916 |  64.684 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr', 'low')                             |      0.929 |  64.967 |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_cqr', 'all')                    |      0.915 |  66.379 |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_cqr', 'low')                    |      0.929 |  65.227 |
| ('native15-real__arima__C0_cgm_only', 30, 'raw', 'all')                             |      0.924 |  68.566 |
| ('native15-real__arima__C0_cgm_only', 30, 'raw', 'low')                             |      0.94  |  71.069 |
| ('native15-real__arima__C0_cgm_only', 60, 'aci', 'all')                             |      0.92  | 122.599 |
| ('native15-real__arima__C0_cgm_only', 60, 'aci', 'low')                             |      0.919 | 126.662 |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr', 'all')                             |      0.912 | 120.538 |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr', 'low')                             |      0.924 | 123.87  |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_cqr', 'all')                    |      0.914 | 120.718 |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_cqr', 'low')                    |      0.926 | 124.63  |
| ('native15-real__arima__C0_cgm_only', 60, 'raw', 'all')                             |      0.921 | 123.312 |
| ('native15-real__arima__C0_cgm_only', 60, 'raw', 'low')                             |      0.925 | 128.009 |
| ('native15-real__arima__C0_cgm_only', 120, 'aci', 'all')                            |      0.914 | 196.494 |
| ('native15-real__arima__C0_cgm_only', 120, 'aci', 'low')                            |      0.916 | 203.894 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr', 'all')                            |      0.905 | 193.052 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr', 'low')                            |      0.906 | 195.071 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_cqr', 'all')                   |      0.907 | 197.746 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_cqr', 'low')                   |      0.906 | 195.545 |
| ('native15-real__arima__C0_cgm_only', 120, 'raw', 'all')                            |      0.914 | 197.016 |
| ('native15-real__arima__C0_cgm_only', 120, 'raw', 'low')                            |      0.916 | 205.325 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'aci', 'all')                          |      0.88  |  56.408 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'aci', 'low')                          |      0.886 |  47.953 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr', 'all')                          |      0.891 |  61.336 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr', 'low')                          |      0.881 |  51.714 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'all')                 |      0.895 |  62.478 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'low')                 |      0.881 |  51.757 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'raw', 'all')                          |      0.873 |  53.971 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'raw', 'low')                          |      0.883 |  45.61  |
| ('native15-real__chronos2__C0_cgm_only', 60, 'aci', 'all')                          |      0.877 |  97.285 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'aci', 'low')                          |      0.867 |  81.52  |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr', 'all')                          |      0.911 | 108.03  |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr', 'low')                          |      0.903 |  89.963 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'all')                 |      0.906 | 108.394 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'low')                 |      0.903 |  90.085 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'raw', 'all')                          |      0.867 |  93.359 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'raw', 'low')                          |      0.858 |  77.935 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'aci', 'all')                         |      0.874 | 150.945 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'aci', 'low')                         |      0.88  | 136.938 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr', 'all')                         |      0.898 | 162.722 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr', 'low')                         |      0.898 | 143.87  |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'all')                |      0.902 | 166.279 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'low')                |      0.896 | 143.747 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'raw', 'all')                         |      0.867 | 147.325 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'raw', 'low')                         |      0.871 | 133.159 |
| ('native15-real__chronos2__C2_physio_past', 30, 'aci', 'all')                       |      0.89  |  56.714 |
| ('native15-real__chronos2__C2_physio_past', 30, 'aci', 'low')                       |      0.893 |  47.548 |
| ('native15-real__chronos2__C2_physio_past', 30, 'cqr', 'all')                       |      0.898 |  61.475 |
| ('native15-real__chronos2__C2_physio_past', 30, 'cqr', 'low')                       |      0.908 |  51.672 |
| ('native15-real__chronos2__C2_physio_past', 30, 'mondrian_cqr', 'all')              |      0.904 |  63.659 |
| ('native15-real__chronos2__C2_physio_past', 30, 'mondrian_cqr', 'low')              |      0.908 |  51.813 |
| ('native15-real__chronos2__C2_physio_past', 30, 'raw', 'all')                       |      0.882 |  54.99  |
| ('native15-real__chronos2__C2_physio_past', 30, 'raw', 'low')                       |      0.882 |  45.627 |
| ('native15-real__chronos2__C2_physio_past', 60, 'aci', 'all')                       |      0.884 |  96.859 |
| ('native15-real__chronos2__C2_physio_past', 60, 'aci', 'low')                       |      0.882 |  80.449 |
| ('native15-real__chronos2__C2_physio_past', 60, 'cqr', 'all')                       |      0.918 | 108.791 |
| ('native15-real__chronos2__C2_physio_past', 60, 'cqr', 'low')                       |      0.91  |  91.833 |
| ('native15-real__chronos2__C2_physio_past', 60, 'mondrian_cqr', 'all')              |      0.919 | 109.02  |
| ('native15-real__chronos2__C2_physio_past', 60, 'mondrian_cqr', 'low')              |      0.91  |  92.059 |
| ('native15-real__chronos2__C2_physio_past', 60, 'raw', 'all')                       |      0.877 |  93.894 |
| ('native15-real__chronos2__C2_physio_past', 60, 'raw', 'low')                       |      0.865 |  77.1   |
| ('native15-real__chronos2__C2_physio_past', 120, 'aci', 'all')                      |      0.882 | 147.762 |
| ('native15-real__chronos2__C2_physio_past', 120, 'aci', 'low')                      |      0.888 | 133.165 |
| ('native15-real__chronos2__C2_physio_past', 120, 'cqr', 'all')                      |      0.901 | 157.78  |
| ('native15-real__chronos2__C2_physio_past', 120, 'cqr', 'low')                      |      0.895 | 141.369 |
| ('native15-real__chronos2__C2_physio_past', 120, 'mondrian_cqr', 'all')             |      0.91  | 164.445 |
| ('native15-real__chronos2__C2_physio_past', 120, 'mondrian_cqr', 'low')             |      0.888 | 140.968 |
| ('native15-real__chronos2__C2_physio_past', 120, 'raw', 'all')                      |      0.876 | 144.654 |
| ('native15-real__chronos2__C2_physio_past', 120, 'raw', 'low')                      |      0.886 | 129.977 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'aci', 'all')                        |      0.896 |  57.264 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'aci', 'low')                        |      0.902 |  49.939 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'cqr', 'all')                        |      0.889 |  60.732 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'cqr', 'low')                        |      0.91  |  51.495 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'mondrian_cqr', 'all')               |      0.893 |  61.762 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'mondrian_cqr', 'low')               |      0.91  |  51.642 |
| ('native15-real__chronos2__C3_physio_tod', 30, 'raw', 'all')                        |      0.892 |  55.66  |
| ('native15-real__chronos2__C3_physio_tod', 30, 'raw', 'low')                        |      0.898 |  48.079 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'aci', 'all')                        |      0.881 |  96.224 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'aci', 'low')                        |      0.885 |  82.319 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'cqr', 'all')                        |      0.912 | 107.967 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'cqr', 'low')                        |      0.891 |  92.392 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'mondrian_cqr', 'all')               |      0.913 | 109.129 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'mondrian_cqr', 'low')               |      0.891 |  92.638 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'raw', 'all')                        |      0.868 |  93.072 |
| ('native15-real__chronos2__C3_physio_tod', 60, 'raw', 'low')                        |      0.851 |  79.249 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'aci', 'all')                       |      0.876 | 146.319 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'aci', 'low')                       |      0.877 | 136.99  |
| ('native15-real__chronos2__C3_physio_tod', 120, 'cqr', 'all')                       |      0.892 | 157.766 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'cqr', 'low')                       |      0.897 | 144.286 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'mondrian_cqr', 'all')              |      0.902 | 164.3   |
| ('native15-real__chronos2__C3_physio_tod', 120, 'mondrian_cqr', 'low')              |      0.896 | 143.916 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'raw', 'all')                       |      0.868 | 142.152 |
| ('native15-real__chronos2__C3_physio_tod', 120, 'raw', 'low')                       |      0.875 | 132.153 |
| ('native15-real__chronos2__C4_announced', 30, 'aci', 'all')                         |      0.895 |  57.572 |
| ('native15-real__chronos2__C4_announced', 30, 'aci', 'low')                         |      0.899 |  50.304 |
| ('native15-real__chronos2__C4_announced', 30, 'cqr', 'all')                         |      0.896 |  61.89  |
| ('native15-real__chronos2__C4_announced', 30, 'cqr', 'low')                         |      0.914 |  53.245 |
| ('native15-real__chronos2__C4_announced', 30, 'mondrian_cqr', 'all')                |      0.901 |  62.56  |
| ('native15-real__chronos2__C4_announced', 30, 'mondrian_cqr', 'low')                |      0.916 |  53.388 |
| ('native15-real__chronos2__C4_announced', 30, 'raw', 'all')                         |      0.887 |  56.063 |
| ('native15-real__chronos2__C4_announced', 30, 'raw', 'low')                         |      0.895 |  48.477 |
| ('native15-real__chronos2__C4_announced', 60, 'aci', 'all')                         |      0.888 |  96.169 |
| ('native15-real__chronos2__C4_announced', 60, 'aci', 'low')                         |      0.897 |  82.091 |
| ('native15-real__chronos2__C4_announced', 60, 'cqr', 'all')                         |      0.907 | 108.35  |
| ('native15-real__chronos2__C4_announced', 60, 'cqr', 'low')                         |      0.892 |  92.229 |
| ('native15-real__chronos2__C4_announced', 60, 'mondrian_cqr', 'all')                |      0.908 | 109.089 |
| ('native15-real__chronos2__C4_announced', 60, 'mondrian_cqr', 'low')                |      0.892 |  92.345 |
| ('native15-real__chronos2__C4_announced', 60, 'raw', 'all')                         |      0.877 |  93.572 |
| ('native15-real__chronos2__C4_announced', 60, 'raw', 'low')                         |      0.865 |  79.279 |
| ('native15-real__chronos2__C4_announced', 120, 'aci', 'all')                        |      0.876 | 146.254 |
| ('native15-real__chronos2__C4_announced', 120, 'aci', 'low')                        |      0.875 | 136.618 |
| ('native15-real__chronos2__C4_announced', 120, 'cqr', 'all')                        |      0.892 | 158.02  |
| ('native15-real__chronos2__C4_announced', 120, 'cqr', 'low')                        |      0.894 | 144.697 |
| ('native15-real__chronos2__C4_announced', 120, 'mondrian_cqr', 'all')               |      0.904 | 164.64  |
| ('native15-real__chronos2__C4_announced', 120, 'mondrian_cqr', 'low')               |      0.889 | 144.082 |
| ('native15-real__chronos2__C4_announced', 120, 'raw', 'all')                        |      0.87  | 142.545 |
| ('native15-real__chronos2__C4_announced', 120, 'raw', 'low')                        |      0.873 | 132.261 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'aci', 'all')                    |      0.876 |  53.556 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'aci', 'low')                    |      0.822 |  43.056 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr', 'all')                    |      0.898 |  57.788 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr', 'low')                    |      0.858 |  46.323 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_cqr', 'all')           |      0.898 |  58.694 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_cqr', 'low')           |      0.858 |  46.477 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'raw', 'all')                    |      0.865 |  50.964 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'raw', 'low')                    |      0.808 |  39.85  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'aci', 'all')                    |      0.884 |  92.978 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'aci', 'low')                    |      0.872 |  74.081 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr', 'all')                    |      0.909 | 103.575 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr', 'low')                    |      0.895 |  84.873 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_cqr', 'all')           |      0.909 | 104.759 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_cqr', 'low')           |      0.895 |  85.21  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'raw', 'all')                    |      0.876 |  90.032 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'raw', 'low')                    |      0.852 |  71.292 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'aci', 'all')                   |      0.889 | 142.252 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'aci', 'low')                   |      0.897 | 126.014 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr', 'all')                   |      0.905 | 155.493 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr', 'low')                   |      0.917 | 139.513 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_cqr', 'all')          |      0.915 | 159.981 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_cqr', 'low')          |      0.917 | 139.513 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'raw', 'all')                   |      0.885 | 140.84  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'raw', 'low')                   |      0.895 | 124.575 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'aci', 'all')           |      0.891 |  57.96  |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'aci', 'low')           |      0.875 |  50.491 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'cqr', 'all')           |      0.885 |  61.548 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'cqr', 'low')           |      0.907 |  53.225 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'mondrian_cqr', 'all')  |      0.886 |  62.137 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'mondrian_cqr', 'low')  |      0.907 |  53.266 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'raw', 'all')           |      0.881 |  56.063 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 30, 'raw', 'low')           |      0.869 |  48.477 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'aci', 'all')           |      0.876 |  97.448 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'aci', 'low')           |      0.848 |  83.519 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'cqr', 'all')           |      0.907 | 107.405 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'cqr', 'low')           |      0.884 |  92.432 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'mondrian_cqr', 'all')  |      0.91  | 108.976 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'mondrian_cqr', 'low')  |      0.884 |  92.504 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'raw', 'all')           |      0.867 |  93.572 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 60, 'raw', 'low')           |      0.847 |  79.279 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'aci', 'all')          |      0.875 | 146.232 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'aci', 'low')          |      0.874 | 136.485 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'cqr', 'all')          |      0.893 | 158.019 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'cqr', 'low')          |      0.893 | 144.973 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'mondrian_cqr', 'all') |      0.903 | 164.48  |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'mondrian_cqr', 'low') |      0.886 | 144.37  |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'raw', 'all')          |      0.87  | 142.545 |
| ('native15-real__chronos2_physio_hybrid__C4_announced', 120, 'raw', 'low')          |      0.868 | 132.261 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'aci', 'all')                              |      0.877 |  55.208 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'aci', 'low')                              |      0.882 |  49.477 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr', 'all')                              |      0.895 |  63.333 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr', 'low')                              |      0.91  |  58.436 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'all')                     |      0.898 |  64.579 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'low')                     |      0.912 |  58.689 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'raw', 'all')                              |      0.865 |  53.501 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'raw', 'low')                              |      0.876 |  48.162 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'aci', 'all')                              |      0.865 | 101.661 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'aci', 'low')                              |      0.84  |  95.788 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr', 'all')                              |      0.914 | 118.292 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr', 'low')                              |      0.915 | 115.018 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'all')                     |      0.918 | 120.51  |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'low')                     |      0.917 | 115.089 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'raw', 'all')                              |      0.854 |  97.748 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'raw', 'low')                              |      0.832 |  92.394 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'aci', 'all')                             |      0.857 | 154.27  |
| ('native15-real__lgbm__C0_cgm_only', 120, 'aci', 'low')                             |      0.842 | 144.718 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr', 'all')                             |      0.91  | 173.125 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr', 'low')                             |      0.917 | 163.678 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'all')                    |      0.917 | 178.605 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'low')                    |      0.917 | 163.541 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'raw', 'all')                             |      0.843 | 150.253 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'raw', 'low')                             |      0.815 | 140.584 |
| ('native15-real__lgbm__C2_physio_past', 30, 'aci', 'all')                           |      0.883 |  54.567 |
| ('native15-real__lgbm__C2_physio_past', 30, 'aci', 'low')                           |      0.877 |  45.359 |
| ('native15-real__lgbm__C2_physio_past', 30, 'cqr', 'all')                           |      0.899 |  61.304 |
| ('native15-real__lgbm__C2_physio_past', 30, 'cqr', 'low')                           |      0.897 |  52.545 |
| ('native15-real__lgbm__C2_physio_past', 30, 'mondrian_cqr', 'all')                  |      0.905 |  63.768 |
| ('native15-real__lgbm__C2_physio_past', 30, 'mondrian_cqr', 'low')                  |      0.897 |  52.674 |
| ('native15-real__lgbm__C2_physio_past', 30, 'raw', 'all')                           |      0.871 |  53.058 |
| ('native15-real__lgbm__C2_physio_past', 30, 'raw', 'low')                           |      0.871 |  44.445 |
| ('native15-real__lgbm__C2_physio_past', 60, 'aci', 'all')                           |      0.866 |  98.907 |
| ('native15-real__lgbm__C2_physio_past', 60, 'aci', 'low')                           |      0.865 |  91.736 |
| ('native15-real__lgbm__C2_physio_past', 60, 'cqr', 'all')                           |      0.91  | 114.53  |
| ('native15-real__lgbm__C2_physio_past', 60, 'cqr', 'low')                           |      0.913 | 108.256 |
| ('native15-real__lgbm__C2_physio_past', 60, 'mondrian_cqr', 'all')                  |      0.909 | 115.342 |
| ('native15-real__lgbm__C2_physio_past', 60, 'mondrian_cqr', 'low')                  |      0.913 | 108.256 |
| ('native15-real__lgbm__C2_physio_past', 60, 'raw', 'all')                           |      0.854 |  95.217 |
| ('native15-real__lgbm__C2_physio_past', 60, 'raw', 'low')                           |      0.851 |  87.908 |
| ('native15-real__lgbm__C2_physio_past', 120, 'aci', 'all')                          |      0.851 | 150.801 |
| ('native15-real__lgbm__C2_physio_past', 120, 'aci', 'low')                          |      0.847 | 143.045 |
| ('native15-real__lgbm__C2_physio_past', 120, 'cqr', 'all')                          |      0.895 | 169.818 |
| ('native15-real__lgbm__C2_physio_past', 120, 'cqr', 'low')                          |      0.893 | 161.389 |
| ('native15-real__lgbm__C2_physio_past', 120, 'mondrian_cqr', 'all')                 |      0.899 | 172.619 |
| ('native15-real__lgbm__C2_physio_past', 120, 'mondrian_cqr', 'low')                 |      0.89  | 160.827 |
| ('native15-real__lgbm__C2_physio_past', 120, 'raw', 'all')                          |      0.836 | 145.043 |
| ('native15-real__lgbm__C2_physio_past', 120, 'raw', 'low')                          |      0.821 | 136.823 |
| ('native15-real__lgbm__C4_announced', 30, 'aci', 'all')                             |      0.871 |  53.226 |
| ('native15-real__lgbm__C4_announced', 30, 'aci', 'low')                             |      0.876 |  44.127 |
| ('native15-real__lgbm__C4_announced', 30, 'cqr', 'all')                             |      0.91  |  62.026 |
| ('native15-real__lgbm__C4_announced', 30, 'cqr', 'low')                             |      0.915 |  52.162 |
| ('native15-real__lgbm__C4_announced', 30, 'mondrian_cqr', 'all')                    |      0.909 |  62.888 |
| ('native15-real__lgbm__C4_announced', 30, 'mondrian_cqr', 'low')                    |      0.917 |  52.305 |
| ('native15-real__lgbm__C4_announced', 30, 'raw', 'all')                             |      0.855 |  51.115 |
| ('native15-real__lgbm__C4_announced', 30, 'raw', 'low')                             |      0.86  |  42.367 |
| ('native15-real__lgbm__C4_announced', 60, 'aci', 'all')                             |      0.858 |  94.124 |
| ('native15-real__lgbm__C4_announced', 60, 'aci', 'low')                             |      0.851 |  82.701 |
| ('native15-real__lgbm__C4_announced', 60, 'cqr', 'all')                             |      0.92  | 111.918 |
| ('native15-real__lgbm__C4_announced', 60, 'cqr', 'low')                             |      0.938 | 100.273 |
| ('native15-real__lgbm__C4_announced', 60, 'mondrian_cqr', 'all')                    |      0.92  | 113.833 |
| ('native15-real__lgbm__C4_announced', 60, 'mondrian_cqr', 'low')                    |      0.938 | 100.273 |
| ('native15-real__lgbm__C4_announced', 60, 'raw', 'all')                             |      0.843 |  90.48  |
| ('native15-real__lgbm__C4_announced', 60, 'raw', 'low')                             |      0.832 |  78.578 |
| ('native15-real__lgbm__C4_announced', 120, 'aci', 'all')                            |      0.836 | 140.97  |
| ('native15-real__lgbm__C4_announced', 120, 'aci', 'low')                            |      0.816 | 127.431 |
| ('native15-real__lgbm__C4_announced', 120, 'cqr', 'all')                            |      0.907 | 168.781 |
| ('native15-real__lgbm__C4_announced', 120, 'cqr', 'low')                            |      0.93  | 154.673 |
| ('native15-real__lgbm__C4_announced', 120, 'mondrian_cqr', 'all')                   |      0.915 | 172.135 |
| ('native15-real__lgbm__C4_announced', 120, 'mondrian_cqr', 'low')                   |      0.929 | 154.408 |
| ('native15-real__lgbm__C4_announced', 120, 'raw', 'all')                            |      0.808 | 133.915 |
| ('native15-real__lgbm__C4_announced', 120, 'raw', 'low')                            |      0.787 | 120.233 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'aci', 'all')                        |      0.83  |  51.837 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'aci', 'low')                        |      0.876 |  54.797 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr', 'all')                        |      0.904 |  66.91  |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr', 'low')                        |      0.954 |  70.298 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_cqr', 'all')               |      0.917 |  70.377 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_cqr', 'low')               |      0.954 |  70.319 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'raw', 'all')                        |      0.796 |  47.543 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'raw', 'low')                        |      0.846 |  50.326 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'aci', 'all')                        |      0.812 |  90.691 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'aci', 'low')                        |      0.851 |  95.22  |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr', 'all')                        |      0.907 | 118.463 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr', 'low')                        |      0.943 | 122.772 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_cqr', 'all')               |      0.911 | 123.911 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_cqr', 'low')               |      0.943 | 122.772 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'raw', 'all')                        |      0.774 |  82.361 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'raw', 'low')                        |      0.815 |  86.546 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'aci', 'all')                       |      0.789 | 130.612 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'aci', 'low')                       |      0.81  | 134.501 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr', 'all')                       |      0.905 | 173.401 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr', 'low')                       |      0.932 | 172.364 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_cqr', 'all')              |      0.91  | 178.752 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_cqr', 'low')              |      0.932 | 171.582 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'raw', 'all')                       |      0.721 | 117.406 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'raw', 'low')                       |      0.725 | 122.085 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'aci', 'all')                     |      0.828 |  50.47  |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'aci', 'low')                     |      0.895 |  52.77  |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'cqr', 'all')                     |      0.902 |  62.983 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'cqr', 'low')                     |      0.955 |  65.802 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'mondrian_cqr', 'all')            |      0.917 |  66.596 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'mondrian_cqr', 'low')            |      0.955 |  65.802 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'raw', 'all')                     |      0.781 |  46.109 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'raw', 'low')                     |      0.859 |  48.05  |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'aci', 'all')                     |      0.82  |  88.94  |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'aci', 'low')                     |      0.892 |  91.529 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'cqr', 'all')                     |      0.91  | 114.207 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'cqr', 'low')                     |      0.954 | 116.105 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'mondrian_cqr', 'all')            |      0.919 | 120.371 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'mondrian_cqr', 'low')            |      0.954 | 116.536 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'raw', 'all')                     |      0.782 |  80.35  |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'raw', 'low')                     |      0.857 |  82.606 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'aci', 'all')                    |      0.79  | 129.547 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'aci', 'low')                    |      0.854 | 134.012 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'cqr', 'all')                    |      0.896 | 170.538 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'cqr', 'low')                    |      0.929 | 172.089 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'mondrian_cqr', 'all')           |      0.904 | 174.793 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'mondrian_cqr', 'low')           |      0.926 | 170.422 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'raw', 'all')                    |      0.724 | 114.123 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'raw', 'low')                    |      0.776 | 119.992 |
| ('native15-real__persistence__C0_cgm_only', 30, 'aci', 'all')                       |      0.922 |  81.803 |
| ('native15-real__persistence__C0_cgm_only', 30, 'aci', 'low')                       |      0.961 |  85.294 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr', 'all')                       |      0.915 |  81.237 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr', 'low')                       |      0.957 |  81.682 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'all')              |      0.921 |  84.534 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'low')              |      0.957 |  81.446 |
| ('native15-real__persistence__C0_cgm_only', 30, 'raw', 'all')                       |      0.924 |  82.489 |
| ('native15-real__persistence__C0_cgm_only', 30, 'raw', 'low')                       |      0.957 |  86.32  |
| ('native15-real__persistence__C0_cgm_only', 60, 'aci', 'all')                       |      0.917 | 136.065 |
| ('native15-real__persistence__C0_cgm_only', 60, 'aci', 'low')                       |      0.944 | 141.714 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr', 'all')                       |      0.912 | 135.975 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr', 'low')                       |      0.939 | 138.447 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'all')              |      0.913 | 137.988 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'low')              |      0.939 | 139.211 |
| ('native15-real__persistence__C0_cgm_only', 60, 'raw', 'all')                       |      0.92  | 137.052 |
| ('native15-real__persistence__C0_cgm_only', 60, 'raw', 'low')                       |      0.948 | 143.433 |
| ('native15-real__persistence__C0_cgm_only', 120, 'aci', 'all')                      |      0.914 | 207.397 |
| ('native15-real__persistence__C0_cgm_only', 120, 'aci', 'low')                      |      0.93  | 217.342 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr', 'all')                      |      0.915 | 207.691 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr', 'low')                      |      0.931 | 206.136 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'all')             |      0.915 | 207.679 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'low')             |      0.933 | 206.747 |
| ('native15-real__persistence__C0_cgm_only', 120, 'raw', 'all')                      |      0.915 | 207.474 |
| ('native15-real__persistence__C0_cgm_only', 120, 'raw', 'low')                      |      0.934 | 217.865 |

## Hypoglycemia onset risk
|   auroc |   auprc |   brier |   ece |   prevalence | run                                                 |   window_min | recalibrated   |
|--------:|--------:|--------:|------:|-------------:|:----------------------------------------------------|-------------:|:---------------|
|   0.848 |   0.186 |   0.045 | 0.004 |        0.054 | native15-real__arima__C0_cgm_only                   |           60 | True           |
|   0.849 |   0.184 |   0.046 | 0.004 |        0.054 | native15-real__chronos2__C0_cgm_only                |           60 | True           |
|   0.855 |   0.189 |   0.045 | 0.001 |        0.054 | native15-real__chronos2__C2_physio_past             |           60 | True           |
|   0.854 |   0.19  |   0.045 | 0.001 |        0.054 | native15-real__chronos2__C3_physio_tod              |           60 | True           |
|   0.855 |   0.193 |   0.045 | 0.002 |        0.054 | native15-real__chronos2__C4_announced               |           60 | True           |
|   0.857 |   0.181 |   0.045 | 0.013 |        0.054 | native15-real__chronos2_ctx7d__C0_cgm_only          |           60 | True           |
|   0.854 |   0.195 |   0.045 | 0.004 |        0.054 | native15-real__chronos2_physio_hybrid__C4_announced |           60 | True           |
|   0.855 |   0.19  |   0.045 | 0.002 |        0.054 | native15-real__lgbm__C0_cgm_only                    |           60 | True           |
|   0.847 |   0.18  |   0.046 | 0.001 |        0.054 | native15-real__lgbm__C2_physio_past                 |           60 | True           |
|   0.846 |   0.179 |   0.046 | 0.002 |        0.054 | native15-real__lgbm__C4_announced                   |           60 | True           |
|   0.85  |   0.176 |   0.046 | 0.008 |        0.054 | native15-real__lgbm_local__C0_cgm_only              |           60 | True           |
|   0.84  |   0.168 |   0.046 | 0.012 |        0.054 | native15-real__lgbm_local__C2_physio_past           |           60 | True           |
|   0.822 |   0.162 |   0.047 | 0.004 |        0.054 | native15-real__persistence__C0_cgm_only             |           60 | True           |

## Alarms (event level)
| run                                                 |   sensitivity |   false_alarms_per_day |   median_lead_min |
|:----------------------------------------------------|--------------:|-----------------------:|------------------:|
| native15-real__arima__C0_cgm_only                   |          0.78 |                   4.59 |             32.5  |
| native15-real__chronos2__C0_cgm_only                |          0.79 |                   5.2  |             33.57 |
| native15-real__chronos2__C2_physio_past             |          0.88 |                   5.67 |             33.41 |
| native15-real__chronos2__C3_physio_tod              |          0.83 |                   4.79 |             32.39 |
| native15-real__chronos2__C4_announced               |          0.84 |                   4.73 |             33.41 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |          0.78 |                   4.23 |             31.79 |
| native15-real__chronos2_physio_hybrid__C4_announced |          0.88 |                   5.79 |             33.41 |
| native15-real__lgbm__C0_cgm_only                    |          0.86 |                   6.69 |             33.41 |
| native15-real__lgbm__C2_physio_past                 |          0.79 |                   5.06 |             32.14 |
| native15-real__lgbm__C4_announced                   |          0.88 |                   6.97 |             33.75 |
| native15-real__lgbm_local__C0_cgm_only              |          0.87 |                   5.36 |             33.41 |
| native15-real__lgbm_local__C2_physio_past           |          0.85 |                   5.11 |             33.07 |
| native15-real__persistence__C0_cgm_only             |          0.76 |                   5.1  |             31.79 |

## Error grids (% of points)
| run                                                 |   horizon_min |   clarke_zA |   clarke_zB |   clarke_zC |   clarke_zD |   clarke_zE |   parkes_zA |   parkes_zB |   parkes_zC |   parkes_zD |   parkes_zE |
|:----------------------------------------------------|--------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|
| native15-real__arima__C0_cgm_only                   |            30 |        87.7 |        11.2 |         0.1 |         1   |         0   |        89.9 |         9.6 |         0.5 |         0   |           0 |
| native15-real__arima__C0_cgm_only                   |            60 |        68.8 |        26.3 |         0.6 |         4   |         0.4 |        73.3 |        23.3 |         3.3 |         0.1 |           0 |
| native15-real__arima__C0_cgm_only                   |           120 |        49.2 |        40.2 |         3   |         6.5 |         1.1 |        52.6 |        37.7 |         8.6 |         1.1 |           0 |
| native15-real__chronos2__C0_cgm_only                |            30 |        86.6 |        12.4 |         0   |         1   |         0   |        89.2 |        10.2 |         0.6 |         0   |           0 |
| native15-real__chronos2__C0_cgm_only                |            60 |        68.9 |        26.6 |         0.4 |         3.9 |         0.3 |        72.9 |        23.8 |         3.1 |         0.2 |           0 |
| native15-real__chronos2__C0_cgm_only                |           120 |        50.8 |        39.3 |         1.9 |         7.1 |         0.8 |        54.4 |        36.2 |         8.3 |         1.1 |           0 |
| native15-real__chronos2__C2_physio_past             |            30 |        86.7 |        12   |         0   |         1.4 |         0   |        89.6 |         9.8 |         0.6 |         0   |           0 |
| native15-real__chronos2__C2_physio_past             |            60 |        69.3 |        26.1 |         0.3 |         4.1 |         0.2 |        72.9 |        23.8 |         3.2 |         0.2 |           0 |
| native15-real__chronos2__C2_physio_past             |           120 |        49.6 |        40   |         1.9 |         7.9 |         0.6 |        52.1 |        37.5 |         9.5 |         0.8 |           0 |
| native15-real__chronos2__C3_physio_tod              |            30 |        87.1 |        11.6 |         0   |         1.2 |         0   |        88.9 |        10.6 |         0.5 |         0   |           0 |
| native15-real__chronos2__C3_physio_tod              |            60 |        69.4 |        25.8 |         0.3 |         4.2 |         0.2 |        72.7 |        23.9 |         3.2 |         0.2 |           0 |
| native15-real__chronos2__C3_physio_tod              |           120 |        49.5 |        39.9 |         1.7 |         8.5 |         0.4 |        52.1 |        37.4 |         9.8 |         0.7 |           0 |
| native15-real__chronos2__C4_announced               |            30 |        87.1 |        11.5 |         0   |         1.3 |         0   |        89.2 |        10.3 |         0.5 |         0   |           0 |
| native15-real__chronos2__C4_announced               |            60 |        70.1 |        25.3 |         0.3 |         4.1 |         0.2 |        72.8 |        23.8 |         3.2 |         0.2 |           0 |
| native15-real__chronos2__C4_announced               |           120 |        49.7 |        40   |         1.5 |         8.3 |         0.4 |        52.1 |        37.7 |         9.5 |         0.7 |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |            30 |        87.2 |        11.5 |         0   |         1.2 |         0   |        89.7 |         9.8 |         0.5 |         0   |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |            60 |        71   |        24.7 |         0.2 |         3.9 |         0.2 |        73.9 |        23.2 |         2.8 |         0.2 |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |           120 |        52.4 |        37.5 |         1.4 |         8.2 |         0.5 |        55   |        36   |         8.1 |         0.9 |           0 |
| native15-real__chronos2_physio_hybrid__C4_announced |            30 |        86.8 |        11.6 |         0   |         1.5 |         0   |        89.6 |        10   |         0.4 |         0   |           0 |
| native15-real__chronos2_physio_hybrid__C4_announced |            60 |        68.9 |        26   |         0.3 |         4.6 |         0.2 |        73.6 |        22.9 |         3.3 |         0.2 |           0 |
| native15-real__chronos2_physio_hybrid__C4_announced |           120 |        49.2 |        40.1 |         1.7 |         8.6 |         0.4 |        51.5 |        38   |         9.7 |         0.8 |           0 |
| native15-real__lgbm__C0_cgm_only                    |            30 |        87.9 |        10.4 |         0.1 |         1.7 |         0   |        89.8 |         9.7 |         0.5 |         0   |           0 |
| native15-real__lgbm__C0_cgm_only                    |            60 |        69.2 |        24.1 |         0.3 |         6.3 |         0.1 |        72.7 |        23.7 |         3.4 |         0.2 |           0 |
| native15-real__lgbm__C0_cgm_only                    |           120 |        47.1 |        39.8 |         1   |        11.7 |         0.4 |        49.3 |        38.3 |        11.5 |         0.9 |           0 |
| native15-real__lgbm__C2_physio_past                 |            30 |        87.4 |        10.8 |         0.1 |         1.7 |         0   |        89.8 |         9.6 |         0.6 |         0   |           0 |
| native15-real__lgbm__C2_physio_past                 |            60 |        69.6 |        23.3 |         0.2 |         6.8 |         0.1 |        72.9 |        22.9 |         4.2 |         0.1 |           0 |
| native15-real__lgbm__C2_physio_past                 |           120 |        46.7 |        40.5 |         0.8 |        11.6 |         0.4 |        48.8 |        39.7 |        10.8 |         0.8 |           0 |
| native15-real__lgbm__C4_announced                   |            30 |        87.6 |        10.9 |         0.1 |         1.5 |         0   |        89.7 |         9.7 |         0.6 |         0   |           0 |
| native15-real__lgbm__C4_announced                   |            60 |        68.8 |        23.7 |         0.4 |         7   |         0.1 |        71.8 |        24.1 |         3.9 |         0.2 |           0 |
| native15-real__lgbm__C4_announced                   |           120 |        45.4 |        41.8 |         0.8 |        11.5 |         0.4 |        47.9 |        40.7 |        10.4 |         1   |           0 |
| native15-real__lgbm_local__C0_cgm_only              |            30 |        84.9 |        12.9 |         0   |         2.3 |         0   |        87.9 |        11.3 |         0.8 |         0   |           0 |
| native15-real__lgbm_local__C0_cgm_only              |            60 |        65.6 |        27.7 |         0.4 |         6.2 |         0.1 |        68.5 |        26.8 |         4.6 |         0.1 |           0 |
| native15-real__lgbm_local__C0_cgm_only              |           120 |        44.9 |        41.7 |         1.5 |        11.1 |         0.7 |        46.8 |        39.4 |        11.5 |         2.3 |           0 |
| native15-real__lgbm_local__C2_physio_past           |            30 |        85.8 |        12   |         0   |         2.2 |         0   |        88   |        11.2 |         0.8 |         0   |           0 |
| native15-real__lgbm_local__C2_physio_past           |            60 |        66.5 |        26.8 |         0.4 |         6.3 |         0   |        69.6 |        25.9 |         4.3 |         0.2 |           0 |
| native15-real__lgbm_local__C2_physio_past           |           120 |        47.4 |        40.1 |         1.4 |        10.3 |         0.8 |        49.8 |        37.4 |        10.9 |         1.9 |           0 |
| native15-real__persistence__C0_cgm_only             |            30 |        82.5 |        16   |         0   |         1.5 |         0   |        84.3 |        14.9 |         0.8 |         0   |           0 |
| native15-real__persistence__C0_cgm_only             |            60 |        66.1 |        28.7 |         0.7 |         4   |         0.4 |        67.6 |        28.7 |         3.6 |         0.1 |           0 |
| native15-real__persistence__C0_cgm_only             |           120 |        48.2 |        40.9 |         3   |         6.4 |         1.4 |        51.1 |        38   |         9.3 |         1.5 |           0 |

## Runtime
| run                                                 |   ms_per_forecast |
|:----------------------------------------------------|------------------:|
| native15-real__arima__C0_cgm_only                   |              4.24 |
| native15-real__chronos2__C0_cgm_only                |             17.51 |
| native15-real__chronos2__C2_physio_past             |            298.36 |
| native15-real__chronos2__C3_physio_tod              |            117.36 |
| native15-real__chronos2__C4_announced               |            474.23 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |             50.81 |
| native15-real__chronos2_physio_hybrid__C4_announced |            415.13 |
| native15-real__lgbm__C0_cgm_only                    |              0.52 |
| native15-real__lgbm__C2_physio_past                 |              1.3  |
| native15-real__lgbm__C4_announced                   |              0.8  |
| native15-real__lgbm_local__C0_cgm_only              |              0.34 |
| native15-real__lgbm_local__C2_physio_past           |              0.36 |
| native15-real__persistence__C0_cgm_only             |              0    |
