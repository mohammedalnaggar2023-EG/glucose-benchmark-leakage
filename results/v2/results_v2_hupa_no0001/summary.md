# Results summary
scoring: real readings, alpha=0.1

## Accuracy (mean over patients)
|                                                     |   rmse |   mae |   mard |   wql |
|:----------------------------------------------------|-------:|------:|-------:|------:|
| ('native15-real__arima__C0_cgm_only', 30)           |  18.95 | 13.22 |   9.88 |  7.38 |
| ('native15-real__arima__C0_cgm_only', 60)           |  34.53 | 24.8  |  18.65 | 13.4  |
| ('native15-real__arima__C0_cgm_only', 120)          |  54.59 | 40.73 |  31.65 | 21.2  |
| ('native15-real__chronos2__C0_cgm_only', 30)        |  19.2  | 13.45 |  10.09 |  7.03 |
| ('native15-real__chronos2__C0_cgm_only', 60)        |  33.73 | 24.27 |  18.35 | 12.41 |
| ('native15-real__chronos2__C0_cgm_only', 120)       |  51.47 | 38.79 |  30.29 | 19.17 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30)  |  18.59 | 12.95 |   9.8  |  6.71 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60)  |  32.33 | 23.13 |  17.61 | 11.72 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120) |  48.06 | 36.31 |  28.59 | 17.52 |
| ('native15-real__lgbm__C0_cgm_only', 30)            |  18.89 | 13.28 |  10.07 |  6.98 |
| ('native15-real__lgbm__C0_cgm_only', 60)            |  33.18 | 24.06 |  18.75 | 12.49 |
| ('native15-real__lgbm__C0_cgm_only', 120)           |  51.16 | 39.61 |  31.7  | 19.51 |
| ('native15-real__lgbm_local__C0_cgm_only', 30)      |  20.08 | 14.46 |  11.03 |  7.68 |
| ('native15-real__lgbm_local__C0_cgm_only', 60)      |  35.11 | 26.09 |  20.51 | 13.75 |
| ('native15-real__lgbm_local__C0_cgm_only', 120)     |  54.26 | 42.65 |  35.77 | 21.81 |
| ('native15-real__nhits__C0_cgm_only', 30)           |  20.64 | 14.87 |  11.23 |  7.83 |
| ('native15-real__nhits__C0_cgm_only', 60)           |  34.93 | 25.67 |  19.76 | 13.48 |
| ('native15-real__nhits__C0_cgm_only', 120)          |  51.83 | 40.18 |  32.02 | 20.01 |
| ('native15-real__persistence__C0_cgm_only', 30)     |  22.5  | 15.97 |  11.8  |  8.66 |
| ('native15-real__persistence__C0_cgm_only', 60)     |  37.66 | 27.4  |  20.49 | 14.51 |
| ('native15-real__persistence__C0_cgm_only', 120)    |  57.06 | 42.83 |  33.07 | 22.14 |
| ('native15-real__timesfm25__C0_cgm_only', 30)       |  18.41 | 12.92 |   9.75 |  6.82 |
| ('native15-real__timesfm25__C0_cgm_only', 60)       |  32.83 | 23.61 |  17.9  | 12.38 |
| ('native15-real__timesfm25__C0_cgm_only', 120)      |  49.83 | 37.68 |  29.49 | 19.03 |

## Accuracy by insulin delivery (CSII vs MDI)
|                                                     |   False |   True |
|:----------------------------------------------------|--------:|-------:|
| ('native15-real__arima__C0_cgm_only', 30)           |   20.02 |  18.05 |
| ('native15-real__arima__C0_cgm_only', 60)           |   37.3  |  32.18 |
| ('native15-real__arima__C0_cgm_only', 120)          |   57.24 |  52.36 |
| ('native15-real__chronos2__C0_cgm_only', 30)        |   20.7  |  17.92 |
| ('native15-real__chronos2__C0_cgm_only', 60)        |   36.63 |  31.27 |
| ('native15-real__chronos2__C0_cgm_only', 120)       |   53.58 |  49.69 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30)  |   19.97 |  17.41 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60)  |   35.02 |  30.05 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120) |   49.64 |  46.72 |
| ('native15-real__lgbm__C0_cgm_only', 30)            |   19.82 |  18.1  |
| ('native15-real__lgbm__C0_cgm_only', 60)            |   35.37 |  31.32 |
| ('native15-real__lgbm__C0_cgm_only', 120)           |   53.32 |  49.32 |
| ('native15-real__lgbm_local__C0_cgm_only', 30)      |   21.28 |  19.06 |
| ('native15-real__lgbm_local__C0_cgm_only', 60)      |   36.15 |  34.22 |
| ('native15-real__lgbm_local__C0_cgm_only', 120)     |   53.13 |  55.23 |
| ('native15-real__nhits__C0_cgm_only', 30)           |   21.76 |  19.69 |
| ('native15-real__nhits__C0_cgm_only', 60)           |   37.46 |  32.8  |
| ('native15-real__nhits__C0_cgm_only', 120)          |   53.4  |  50.5  |
| ('native15-real__persistence__C0_cgm_only', 30)     |   24.07 |  21.16 |
| ('native15-real__persistence__C0_cgm_only', 60)     |   40.56 |  35.21 |
| ('native15-real__persistence__C0_cgm_only', 120)    |   60.03 |  54.55 |
| ('native15-real__timesfm25__C0_cgm_only', 30)       |   19.66 |  17.36 |
| ('native15-real__timesfm25__C0_cgm_only', 60)       |   35.67 |  30.42 |
| ('native15-real__timesfm25__C0_cgm_only', 120)      |   51.96 |  48.03 |

## 90% interval coverage / width
|                                                                               |   coverage |   width |
|:------------------------------------------------------------------------------|-----------:|--------:|
| ('native15-real__arima__C0_cgm_only', 30, 'aci', 'all')                       |      0.924 |  68.088 |
| ('native15-real__arima__C0_cgm_only', 30, 'aci', 'low')                       |      0.936 |  70.387 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr', 'all')                       |      0.916 |  64.684 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr', 'low')                       |      0.929 |  64.967 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr_pooled', 'all')                |      0.905 |  62.148 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr_pooled', 'low')                |      0.916 |  64.651 |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_cqr', 'all')              |      0.915 |  66.379 |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_cqr', 'low')              |      0.929 |  65.227 |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_pooled', 'all')           |      0.905 |  62.644 |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_pooled', 'low')           |      0.938 |  69.789 |
| ('native15-real__arima__C0_cgm_only', 30, 'raw', 'all')                       |      0.924 |  68.566 |
| ('native15-real__arima__C0_cgm_only', 30, 'raw', 'low')                       |      0.94  |  71.069 |
| ('native15-real__arima__C0_cgm_only', 60, 'aci', 'all')                       |      0.92  | 122.599 |
| ('native15-real__arima__C0_cgm_only', 60, 'aci', 'low')                       |      0.919 | 126.662 |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr', 'all')                       |      0.912 | 120.538 |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr', 'low')                       |      0.924 | 123.87  |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr_pooled', 'all')                |      0.909 | 117.005 |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr_pooled', 'low')                |      0.909 | 121.702 |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_cqr', 'all')              |      0.914 | 120.718 |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_cqr', 'low')              |      0.926 | 124.63  |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_pooled', 'all')           |      0.912 | 117.465 |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_pooled', 'low')           |      0.937 | 131.639 |
| ('native15-real__arima__C0_cgm_only', 60, 'raw', 'all')                       |      0.921 | 123.312 |
| ('native15-real__arima__C0_cgm_only', 60, 'raw', 'low')                       |      0.925 | 128.009 |
| ('native15-real__arima__C0_cgm_only', 120, 'aci', 'all')                      |      0.914 | 196.494 |
| ('native15-real__arima__C0_cgm_only', 120, 'aci', 'low')                      |      0.916 | 203.894 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr', 'all')                      |      0.905 | 193.052 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr', 'low')                      |      0.906 | 195.071 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr_pooled', 'all')               |      0.902 | 188.22  |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr_pooled', 'low')               |      0.907 | 196.53  |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_cqr', 'all')             |      0.907 | 197.746 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_cqr', 'low')             |      0.906 | 195.545 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_pooled', 'all')          |      0.91  | 188.986 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_pooled', 'low')          |      0.928 | 214.422 |
| ('native15-real__arima__C0_cgm_only', 120, 'raw', 'all')                      |      0.914 | 197.016 |
| ('native15-real__arima__C0_cgm_only', 120, 'raw', 'low')                      |      0.916 | 205.325 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'aci', 'all')                    |      0.88  |  56.408 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'aci', 'low')                    |      0.886 |  47.953 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr', 'all')                    |      0.891 |  61.336 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr', 'low')                    |      0.881 |  51.714 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr_pooled', 'all')             |      0.896 |  58.067 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr_pooled', 'low')             |      0.908 |  49.706 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'all')           |      0.895 |  62.478 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'low')           |      0.881 |  51.757 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_pooled', 'all')        |      0.893 |  57.357 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_pooled', 'low')        |      0.94  |  53.97  |
| ('native15-real__chronos2__C0_cgm_only', 30, 'raw', 'all')                    |      0.873 |  53.971 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'raw', 'low')                    |      0.883 |  45.61  |
| ('native15-real__chronos2__C0_cgm_only', 60, 'aci', 'all')                    |      0.877 |  97.285 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'aci', 'low')                    |      0.867 |  81.52  |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr', 'all')                    |      0.911 | 108.03  |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr', 'low')                    |      0.903 |  89.963 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr_pooled', 'all')             |      0.907 | 104.003 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr_pooled', 'low')             |      0.894 |  88.579 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'all')           |      0.906 | 108.394 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'low')           |      0.903 |  90.085 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_pooled', 'all')        |      0.903 | 104.215 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_pooled', 'low')        |      0.926 |  99.198 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'raw', 'all')                    |      0.867 |  93.359 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'raw', 'low')                    |      0.858 |  77.935 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'aci', 'all')                   |      0.874 | 150.945 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'aci', 'low')                   |      0.88  | 136.938 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr', 'all')                   |      0.898 | 162.722 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr', 'low')                   |      0.898 | 143.87  |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr_pooled', 'all')            |      0.883 | 153.443 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr_pooled', 'low')            |      0.895 | 139.276 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'all')          |      0.902 | 166.279 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'low')          |      0.896 | 143.747 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_pooled', 'all')       |      0.888 | 154.913 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_pooled', 'low')       |      0.91  | 146.409 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'raw', 'all')                   |      0.867 | 147.325 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'raw', 'low')                   |      0.871 | 133.159 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'aci', 'all')              |      0.876 |  53.556 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'aci', 'low')              |      0.822 |  43.056 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr', 'all')              |      0.898 |  57.788 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr', 'low')              |      0.858 |  46.323 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr_pooled', 'all')       |      0.884 |  54.809 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr_pooled', 'low')       |      0.857 |  43.695 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_cqr', 'all')     |      0.898 |  58.694 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_cqr', 'low')     |      0.858 |  46.477 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_pooled', 'all')  |      0.9   |  56.205 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_pooled', 'low')  |      0.908 |  48.289 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'raw', 'all')              |      0.865 |  50.964 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'raw', 'low')              |      0.808 |  39.85  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'aci', 'all')              |      0.884 |  92.978 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'aci', 'low')              |      0.872 |  74.081 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr', 'all')              |      0.909 | 103.575 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr', 'low')              |      0.895 |  84.873 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr_pooled', 'all')       |      0.897 |  96.209 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr_pooled', 'low')       |      0.893 |  77.469 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_cqr', 'all')     |      0.909 | 104.759 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_cqr', 'low')     |      0.895 |  85.21  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_pooled', 'all')  |      0.901 |  96.51  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_pooled', 'low')  |      0.908 |  80.094 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'raw', 'all')              |      0.876 |  90.032 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'raw', 'low')              |      0.852 |  71.292 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'aci', 'all')             |      0.889 | 142.252 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'aci', 'low')             |      0.897 | 126.014 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr', 'all')             |      0.905 | 155.493 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr', 'low')             |      0.917 | 139.513 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr_pooled', 'all')      |      0.895 | 143.851 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr_pooled', 'low')      |      0.909 | 127.586 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_cqr', 'all')    |      0.915 | 159.981 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_cqr', 'low')    |      0.917 | 139.513 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_pooled', 'all') |      0.892 | 145.371 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_pooled', 'low') |      0.88  | 122.234 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'raw', 'all')             |      0.885 | 140.84  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'raw', 'low')             |      0.895 | 124.575 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'aci', 'all')                        |      0.877 |  55.208 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'aci', 'low')                        |      0.882 |  49.477 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr', 'all')                        |      0.895 |  63.333 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr', 'low')                        |      0.91  |  58.436 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr_pooled', 'all')                 |      0.904 |  59.497 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr_pooled', 'low')                 |      0.935 |  54.158 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'all')               |      0.898 |  64.579 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'low')               |      0.912 |  58.689 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_pooled', 'all')            |      0.905 |  60.058 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_pooled', 'low')            |      0.935 |  54.158 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'raw', 'all')                        |      0.865 |  53.501 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'raw', 'low')                        |      0.876 |  48.162 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'aci', 'all')                        |      0.865 | 101.661 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'aci', 'low')                        |      0.84  |  95.788 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr', 'all')                        |      0.914 | 118.292 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr', 'low')                        |      0.915 | 115.018 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr_pooled', 'all')                 |      0.901 | 110.371 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr_pooled', 'low')                 |      0.929 | 105.017 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'all')               |      0.918 | 120.51  |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'low')               |      0.917 | 115.089 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_pooled', 'all')            |      0.905 | 112.355 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_pooled', 'low')            |      0.927 | 102.173 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'raw', 'all')                        |      0.854 |  97.748 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'raw', 'low')                        |      0.832 |  92.394 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'aci', 'all')                       |      0.857 | 154.27  |
| ('native15-real__lgbm__C0_cgm_only', 120, 'aci', 'low')                       |      0.842 | 144.718 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr', 'all')                       |      0.91  | 173.125 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr', 'low')                       |      0.917 | 163.678 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr_pooled', 'all')                |      0.902 | 169.694 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr_pooled', 'low')                |      0.924 | 160.025 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'all')              |      0.917 | 178.605 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'low')              |      0.917 | 163.541 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_pooled', 'all')           |      0.896 | 168.969 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_pooled', 'low')           |      0.898 | 154.137 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'raw', 'all')                       |      0.843 | 150.253 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'raw', 'low')                       |      0.815 | 140.584 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'aci', 'all')                  |      0.83  |  51.837 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'aci', 'low')                  |      0.876 |  54.797 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr', 'all')                  |      0.904 |  66.91  |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr', 'low')                  |      0.954 |  70.298 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr_pooled', 'all')           |      0.895 |  63.139 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr_pooled', 'low')           |      0.945 |  65.922 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_cqr', 'all')         |      0.917 |  70.377 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_cqr', 'low')         |      0.954 |  70.319 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_pooled', 'all')      |      0.899 |  63.533 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_pooled', 'low')      |      0.917 |  58.75  |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'raw', 'all')                  |      0.796 |  47.543 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'raw', 'low')                  |      0.846 |  50.326 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'aci', 'all')                  |      0.812 |  90.691 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'aci', 'low')                  |      0.851 |  95.22  |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr', 'all')                  |      0.907 | 118.463 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr', 'low')                  |      0.943 | 122.772 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr_pooled', 'all')           |      0.897 | 115.217 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr_pooled', 'low')           |      0.958 | 119.402 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_cqr', 'all')         |      0.911 | 123.911 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_cqr', 'low')         |      0.943 | 122.772 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_pooled', 'all')      |      0.895 | 115.04  |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_pooled', 'low')      |      0.913 | 106.489 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'raw', 'all')                  |      0.774 |  82.361 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'raw', 'low')                  |      0.815 |  86.546 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'aci', 'all')                 |      0.789 | 130.612 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'aci', 'low')                 |      0.81  | 134.501 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr', 'all')                 |      0.905 | 173.401 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr', 'low')                 |      0.932 | 172.364 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr_pooled', 'all')          |      0.902 | 168.497 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr_pooled', 'low')          |      0.953 | 173.175 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_cqr', 'all')        |      0.91  | 178.752 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_cqr', 'low')        |      0.932 | 171.582 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_pooled', 'all')     |      0.897 | 168.041 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_pooled', 'low')     |      0.901 | 152.405 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'raw', 'all')                 |      0.721 | 117.406 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'raw', 'low')                 |      0.725 | 122.085 |
| ('native15-real__nhits__C0_cgm_only', 30, 'aci', 'all')                       |      0.893 |  66.851 |
| ('native15-real__nhits__C0_cgm_only', 30, 'aci', 'low')                       |      0.907 |  63.415 |
| ('native15-real__nhits__C0_cgm_only', 30, 'cqr', 'all')                       |      0.9   |  71.782 |
| ('native15-real__nhits__C0_cgm_only', 30, 'cqr', 'low')                       |      0.92  |  68.235 |
| ('native15-real__nhits__C0_cgm_only', 30, 'cqr_pooled', 'all')                |      0.9   |  68.261 |
| ('native15-real__nhits__C0_cgm_only', 30, 'cqr_pooled', 'low')                |      0.927 |  64.837 |
| ('native15-real__nhits__C0_cgm_only', 30, 'mondrian_cqr', 'all')              |      0.904 |  73.877 |
| ('native15-real__nhits__C0_cgm_only', 30, 'mondrian_cqr', 'low')              |      0.92  |  68.03  |
| ('native15-real__nhits__C0_cgm_only', 30, 'mondrian_pooled', 'all')           |      0.9   |  67.641 |
| ('native15-real__nhits__C0_cgm_only', 30, 'mondrian_pooled', 'low')           |      0.902 |  60.657 |
| ('native15-real__nhits__C0_cgm_only', 30, 'raw', 'all')                       |      0.892 |  65.641 |
| ('native15-real__nhits__C0_cgm_only', 30, 'raw', 'low')                       |      0.91  |  62.217 |
| ('native15-real__nhits__C0_cgm_only', 60, 'aci', 'all')                       |      0.872 | 110.518 |
| ('native15-real__nhits__C0_cgm_only', 60, 'aci', 'low')                       |      0.887 | 110.696 |
| ('native15-real__nhits__C0_cgm_only', 60, 'cqr', 'all')                       |      0.891 | 120.269 |
| ('native15-real__nhits__C0_cgm_only', 60, 'cqr', 'low')                       |      0.897 | 116.682 |
| ('native15-real__nhits__C0_cgm_only', 60, 'cqr_pooled', 'all')                |      0.886 | 115.288 |
| ('native15-real__nhits__C0_cgm_only', 60, 'cqr_pooled', 'low')                |      0.901 | 115.174 |
| ('native15-real__nhits__C0_cgm_only', 60, 'mondrian_cqr', 'all')              |      0.896 | 124.306 |
| ('native15-real__nhits__C0_cgm_only', 60, 'mondrian_cqr', 'low')              |      0.893 | 115.709 |
| ('native15-real__nhits__C0_cgm_only', 60, 'mondrian_pooled', 'all')           |      0.89  | 117.612 |
| ('native15-real__nhits__C0_cgm_only', 60, 'mondrian_pooled', 'low')           |      0.866 | 103.717 |
| ('native15-real__nhits__C0_cgm_only', 60, 'raw', 'all')                       |      0.863 | 107.465 |
| ('native15-real__nhits__C0_cgm_only', 60, 'raw', 'low')                       |      0.876 | 107.351 |
| ('native15-real__nhits__C0_cgm_only', 120, 'aci', 'all')                      |      0.87  | 155.499 |
| ('native15-real__nhits__C0_cgm_only', 120, 'aci', 'low')                      |      0.887 | 154.849 |
| ('native15-real__nhits__C0_cgm_only', 120, 'cqr', 'all')                      |      0.903 | 174.292 |
| ('native15-real__nhits__C0_cgm_only', 120, 'cqr', 'low')                      |      0.926 | 165.026 |
| ('native15-real__nhits__C0_cgm_only', 120, 'cqr_pooled', 'all')               |      0.895 | 165.041 |
| ('native15-real__nhits__C0_cgm_only', 120, 'cqr_pooled', 'low')               |      0.903 | 162.934 |
| ('native15-real__nhits__C0_cgm_only', 120, 'mondrian_cqr', 'all')             |      0.908 | 180.073 |
| ('native15-real__nhits__C0_cgm_only', 120, 'mondrian_cqr', 'low')             |      0.923 | 164.17  |
| ('native15-real__nhits__C0_cgm_only', 120, 'mondrian_pooled', 'all')          |      0.889 | 165.973 |
| ('native15-real__nhits__C0_cgm_only', 120, 'mondrian_pooled', 'low')          |      0.856 | 142.389 |
| ('native15-real__nhits__C0_cgm_only', 120, 'raw', 'all')                      |      0.862 | 152.411 |
| ('native15-real__nhits__C0_cgm_only', 120, 'raw', 'low')                      |      0.881 | 150.304 |
| ('native15-real__persistence__C0_cgm_only', 30, 'aci', 'all')                 |      0.922 |  81.803 |
| ('native15-real__persistence__C0_cgm_only', 30, 'aci', 'low')                 |      0.961 |  85.294 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr', 'all')                 |      0.915 |  81.237 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr', 'low')                 |      0.957 |  81.682 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr_pooled', 'all')          |      0.924 |  82.489 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr_pooled', 'low')          |      0.957 |  86.32  |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'all')        |      0.921 |  84.534 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'low')        |      0.957 |  81.446 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_pooled', 'all')     |      0.922 |  81.294 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_pooled', 'low')     |      0.951 |  72.32  |
| ('native15-real__persistence__C0_cgm_only', 30, 'raw', 'all')                 |      0.924 |  82.489 |
| ('native15-real__persistence__C0_cgm_only', 30, 'raw', 'low')                 |      0.957 |  86.32  |
| ('native15-real__persistence__C0_cgm_only', 60, 'aci', 'all')                 |      0.917 | 136.065 |
| ('native15-real__persistence__C0_cgm_only', 60, 'aci', 'low')                 |      0.944 | 141.714 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr', 'all')                 |      0.912 | 135.975 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr', 'low')                 |      0.939 | 138.447 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr_pooled', 'all')          |      0.912 | 133.098 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr_pooled', 'low')          |      0.937 | 139.479 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'all')        |      0.913 | 137.988 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'low')        |      0.939 | 139.211 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_pooled', 'all')     |      0.912 | 132.098 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_pooled', 'low')     |      0.935 | 133.433 |
| ('native15-real__persistence__C0_cgm_only', 60, 'raw', 'all')                 |      0.92  | 137.052 |
| ('native15-real__persistence__C0_cgm_only', 60, 'raw', 'low')                 |      0.948 | 143.433 |
| ('native15-real__persistence__C0_cgm_only', 120, 'aci', 'all')                |      0.914 | 207.397 |
| ('native15-real__persistence__C0_cgm_only', 120, 'aci', 'low')                |      0.93  | 217.342 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr', 'all')                |      0.915 | 207.691 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr', 'low')                |      0.931 | 206.136 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr_pooled', 'all')         |      0.906 | 201.474 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr_pooled', 'low')         |      0.927 | 211.865 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'all')       |      0.915 | 207.679 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'low')       |      0.933 | 206.747 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_pooled', 'all')    |      0.918 | 206.3   |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_pooled', 'low')    |      0.936 | 224.021 |
| ('native15-real__persistence__C0_cgm_only', 120, 'raw', 'all')                |      0.915 | 207.474 |
| ('native15-real__persistence__C0_cgm_only', 120, 'raw', 'low')                |      0.934 | 217.865 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'aci', 'all')                   |      0.888 |  51.134 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'aci', 'low')                   |      0.905 |  45.146 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr', 'all')                   |      0.908 |  59.583 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr', 'low')                   |      0.91  |  51.783 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr_pooled', 'all')            |      0.909 |  55.975 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr_pooled', 'low')            |      0.93  |  50.026 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_cqr', 'all')          |      0.911 |  60.82  |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_cqr', 'low')          |      0.912 |  51.997 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_pooled', 'all')       |      0.908 |  55.88  |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_pooled', 'low')       |      0.943 |  54.703 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'raw', 'all')                   |      0.887 |  50.955 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'raw', 'low')                   |      0.905 |  45.006 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'aci', 'all')                   |      0.851 |  84.713 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'aci', 'low')                   |      0.86  |  76.769 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr', 'all')                   |      0.917 | 108.649 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr', 'low')                   |      0.907 | 100.067 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr_pooled', 'all')            |      0.904 | 103.187 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr_pooled', 'low')            |      0.907 |  95.395 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_cqr', 'all')          |      0.916 | 110.083 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_cqr', 'low')          |      0.909 | 100.743 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_pooled', 'all')       |      0.901 | 103.208 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_pooled', 'low')       |      0.907 |  96.044 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'raw', 'all')                   |      0.848 |  83.8   |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'raw', 'low')                   |      0.856 |  76.008 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'aci', 'all')                  |      0.835 | 127.418 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'aci', 'low')                  |      0.844 | 118.937 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr', 'all')                  |      0.912 | 166.842 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr', 'low')                  |      0.905 | 155.978 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr_pooled', 'all')           |      0.895 | 155.098 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr_pooled', 'low')           |      0.888 | 146.597 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_cqr', 'all')         |      0.913 | 169.957 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_cqr', 'low')         |      0.909 | 156.395 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_pooled', 'all')      |      0.893 | 154.897 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_pooled', 'low')      |      0.899 | 158.486 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'raw', 'all')                  |      0.834 | 126.207 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'raw', 'low')                  |      0.844 | 117.706 |

## Hypoglycemia onset risk
|   auroc |   auprc |   brier |   ece |   prevalence | run                                        |   window_min | recalibrated   |
|--------:|--------:|--------:|------:|-------------:|:-------------------------------------------|-------------:|:---------------|
|   0.848 |   0.186 |   0.045 | 0.004 |        0.054 | native15-real__arima__C0_cgm_only          |           60 | True           |
|   0.849 |   0.184 |   0.046 | 0.004 |        0.054 | native15-real__chronos2__C0_cgm_only       |           60 | True           |
|   0.857 |   0.181 |   0.045 | 0.013 |        0.054 | native15-real__chronos2_ctx7d__C0_cgm_only |           60 | True           |
|   0.855 |   0.19  |   0.045 | 0.002 |        0.054 | native15-real__lgbm__C0_cgm_only           |           60 | True           |
|   0.85  |   0.176 |   0.046 | 0.008 |        0.054 | native15-real__lgbm_local__C0_cgm_only     |           60 | True           |
|   0.832 |   0.17  |   0.046 | 0.003 |        0.054 | native15-real__nhits__C0_cgm_only          |           60 | True           |
|   0.822 |   0.162 |   0.047 | 0.004 |        0.054 | native15-real__persistence__C0_cgm_only    |           60 | True           |
|   0.858 |   0.181 |   0.046 | 0.004 |        0.054 | native15-real__timesfm25__C0_cgm_only      |           60 | True           |

## Alarms (event level)
| run                                        |   sensitivity |   false_alarms_per_day |   median_lead_min |
|:-------------------------------------------|--------------:|-----------------------:|------------------:|
| native15-real__arima__C0_cgm_only          |          0.78 |                   4.59 |             32.5  |
| native15-real__chronos2__C0_cgm_only       |          0.79 |                   5.2  |             33.57 |
| native15-real__chronos2_ctx7d__C0_cgm_only |          0.78 |                   4.23 |             31.79 |
| native15-real__lgbm__C0_cgm_only           |          0.86 |                   6.69 |             33.41 |
| native15-real__lgbm_local__C0_cgm_only     |          0.87 |                   5.36 |             33.41 |
| native15-real__nhits__C0_cgm_only          |          0.8  |                   5.9  |             32.86 |
| native15-real__persistence__C0_cgm_only    |          0.76 |                   5.1  |             31.79 |
| native15-real__timesfm25__C0_cgm_only      |          0.79 |                   4.69 |             31.79 |

## Error grids (% of points)
| run                                        |   horizon_min |   clarke_zA |   clarke_zB |   clarke_zC |   clarke_zD |   clarke_zE |   parkes_zA |   parkes_zB |   parkes_zC |   parkes_zD |   parkes_zE |
|:-------------------------------------------|--------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|
| native15-real__arima__C0_cgm_only          |            30 |        87.7 |        11.2 |         0.1 |         1   |         0   |        89.9 |         9.6 |         0.5 |         0   |           0 |
| native15-real__arima__C0_cgm_only          |            60 |        68.8 |        26.3 |         0.6 |         4   |         0.4 |        73.3 |        23.3 |         3.3 |         0.1 |           0 |
| native15-real__arima__C0_cgm_only          |           120 |        49.2 |        40.2 |         3   |         6.5 |         1.1 |        52.6 |        37.7 |         8.6 |         1.1 |           0 |
| native15-real__chronos2__C0_cgm_only       |            30 |        86.6 |        12.4 |         0   |         1   |         0   |        89.2 |        10.2 |         0.6 |         0   |           0 |
| native15-real__chronos2__C0_cgm_only       |            60 |        68.9 |        26.6 |         0.4 |         3.9 |         0.3 |        72.9 |        23.8 |         3.1 |         0.2 |           0 |
| native15-real__chronos2__C0_cgm_only       |           120 |        50.8 |        39.3 |         1.9 |         7.1 |         0.8 |        54.4 |        36.2 |         8.3 |         1.1 |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only |            30 |        87.2 |        11.5 |         0   |         1.2 |         0   |        89.7 |         9.8 |         0.5 |         0   |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only |            60 |        71   |        24.7 |         0.2 |         3.9 |         0.2 |        73.9 |        23.2 |         2.8 |         0.2 |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only |           120 |        52.4 |        37.5 |         1.4 |         8.2 |         0.5 |        55   |        36   |         8.1 |         0.9 |           0 |
| native15-real__lgbm__C0_cgm_only           |            30 |        87.9 |        10.4 |         0.1 |         1.7 |         0   |        89.8 |         9.7 |         0.5 |         0   |           0 |
| native15-real__lgbm__C0_cgm_only           |            60 |        69.2 |        24.1 |         0.3 |         6.3 |         0.1 |        72.7 |        23.7 |         3.4 |         0.2 |           0 |
| native15-real__lgbm__C0_cgm_only           |           120 |        47.1 |        39.8 |         1   |        11.7 |         0.4 |        49.3 |        38.3 |        11.5 |         0.9 |           0 |
| native15-real__lgbm_local__C0_cgm_only     |            30 |        84.9 |        12.9 |         0   |         2.3 |         0   |        87.9 |        11.3 |         0.8 |         0   |           0 |
| native15-real__lgbm_local__C0_cgm_only     |            60 |        65.6 |        27.7 |         0.4 |         6.2 |         0.1 |        68.5 |        26.8 |         4.6 |         0.1 |           0 |
| native15-real__lgbm_local__C0_cgm_only     |           120 |        44.9 |        41.7 |         1.5 |        11.1 |         0.7 |        46.8 |        39.4 |        11.5 |         2.3 |           0 |
| native15-real__nhits__C0_cgm_only          |            30 |        83.9 |        14.2 |         0   |         1.9 |         0   |        86.8 |        12.7 |         0.5 |         0   |           0 |
| native15-real__nhits__C0_cgm_only          |            60 |        68   |        26.3 |         0.4 |         5.1 |         0.2 |        70.7 |        25.2 |         3.9 |         0.2 |           0 |
| native15-real__nhits__C0_cgm_only          |           120 |        47.4 |        41.2 |         1.3 |         9.6 |         0.4 |        50.2 |        38   |        10.7 |         1.1 |           0 |
| native15-real__persistence__C0_cgm_only    |            30 |        82.5 |        16   |         0   |         1.5 |         0   |        84.3 |        14.9 |         0.8 |         0   |           0 |
| native15-real__persistence__C0_cgm_only    |            60 |        66.1 |        28.7 |         0.7 |         4   |         0.4 |        67.6 |        28.7 |         3.6 |         0.1 |           0 |
| native15-real__persistence__C0_cgm_only    |           120 |        48.2 |        40.9 |         3   |         6.4 |         1.4 |        51.1 |        38   |         9.3 |         1.5 |           0 |
| native15-real__timesfm25__C0_cgm_only      |            30 |        87.9 |        10.7 |         0   |         1.4 |         0   |        90.1 |         9.5 |         0.5 |         0   |           0 |
| native15-real__timesfm25__C0_cgm_only      |            60 |        70.1 |        25.2 |         0.2 |         4.1 |         0.3 |        73.6 |        23.2 |         3   |         0.2 |           0 |
| native15-real__timesfm25__C0_cgm_only      |           120 |        52.1 |        38.2 |         1.5 |         7.4 |         0.7 |        53.9 |        36.2 |         8.9 |         0.9 |           0 |

## Runtime
| run                                        |   ms_per_forecast |
|:-------------------------------------------|------------------:|
| native15-real__arima__C0_cgm_only          |              4.24 |
| native15-real__chronos2__C0_cgm_only       |             17.51 |
| native15-real__chronos2_ctx7d__C0_cgm_only |             50.81 |
| native15-real__lgbm__C0_cgm_only           |              0.52 |
| native15-real__lgbm_local__C0_cgm_only     |              0.34 |
| native15-real__nhits__C0_cgm_only          |              0.04 |
| native15-real__persistence__C0_cgm_only    |              0    |
| native15-real__timesfm25__C0_cgm_only      |             63.72 |
