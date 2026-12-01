# Results summary
scoring: real readings, alpha=0.1

## Accuracy (mean over patients)
|                                                        |   rmse |   mae |   mard |   wql |
|:-------------------------------------------------------|-------:|------:|-------:|------:|
| ('native15-real__arima__C0_cgm_only', 30)              |  19.27 | 13.46 |   9.92 |  7.51 |
| ('native15-real__arima__C0_cgm_only', 60)              |  35.16 | 25.26 |  18.76 | 13.64 |
| ('native15-real__arima__C0_cgm_only', 120)             |  55.02 | 41.22 |  31.69 | 21.35 |
| ('native15-real__chronos2__C0_cgm_only', 30)           |  19.52 | 13.73 |  10.13 |  7.17 |
| ('native15-real__chronos2__C0_cgm_only', 60)           |  34.4  | 24.81 |  18.5  | 12.67 |
| ('native15-real__chronos2__C0_cgm_only', 120)          |  52.17 | 39.39 |  30.35 | 19.45 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30)     |  18.92 | 13.21 |   9.84 |  6.85 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60)     |  33.04 | 23.63 |  17.73 | 12    |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120)    |  48.85 | 36.89 |  28.68 | 17.84 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 30)     |  19.84 | 14.45 |  10.65 |  7.38 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 60)     |  33.54 | 24.58 |  18.3  | 12.48 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 120)    |  49.29 | 37.9  |  29.14 | 18.47 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30)  |  19.68 | 14.1  |  10.51 |  7.31 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60)  |  33.2  | 24.38 |  18.44 | 12.39 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120) |  49.15 | 37.92 |  29.61 | 18.44 |
| ('native15-real__lgbm__C0_cgm_only', 30)               |  19.25 | 13.52 |  10.09 |  7.14 |
| ('native15-real__lgbm__C0_cgm_only', 60)               |  33.91 | 24.52 |  18.78 | 12.76 |
| ('native15-real__lgbm__C0_cgm_only', 120)              |  51.91 | 40.19 |  31.59 | 19.83 |
| ('native15-real__lgbm_local__C0_cgm_only', 30)         |  20.43 | 14.72 |  11.04 |  7.8  |
| ('native15-real__lgbm_local__C0_cgm_only', 60)         |  35.82 | 26.55 |  20.53 | 13.99 |
| ('native15-real__lgbm_local__C0_cgm_only', 120)        |  54.81 | 43.05 |  35.5  | 22    |
| ('native15-real__nhits__C0_cgm_only', 30)              |  21.04 | 15.14 |  11.26 |  7.97 |
| ('native15-real__nhits__C0_cgm_only', 60)              |  35.67 | 26.13 |  19.8  | 13.76 |
| ('native15-real__nhits__C0_cgm_only', 120)             |  52.55 | 40.71 |  31.98 | 20.29 |
| ('native15-real__persistence__C0_cgm_only', 30)        |  22.9  | 16.28 |  11.85 |  8.81 |
| ('native15-real__persistence__C0_cgm_only', 60)        |  38.44 | 27.95 |  20.59 | 14.79 |
| ('native15-real__persistence__C0_cgm_only', 120)       |  57.98 | 43.55 |  33.14 | 22.47 |
| ('native15-real__timesfm25__C0_cgm_only', 30)          |  18.71 | 13.12 |   9.74 |  6.95 |
| ('native15-real__timesfm25__C0_cgm_only', 60)          |  33.46 | 24.11 |  18.02 | 12.64 |
| ('native15-real__timesfm25__C0_cgm_only', 120)         |  50.43 | 38.25 |  29.52 | 19.28 |

## Accuracy by insulin delivery (CSII vs MDI)
|                                                        |   False |   True |
|:-------------------------------------------------------|--------:|-------:|
| ('native15-real__arima__C0_cgm_only', 30)              |   20.02 |  18.69 |
| ('native15-real__arima__C0_cgm_only', 60)              |   37.3  |  33.48 |
| ('native15-real__arima__C0_cgm_only', 120)             |   57.24 |  53.28 |
| ('native15-real__chronos2__C0_cgm_only', 30)           |   20.7  |  18.6  |
| ('native15-real__chronos2__C0_cgm_only', 60)           |   36.63 |  32.64 |
| ('native15-real__chronos2__C0_cgm_only', 120)          |   53.58 |  51.06 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30)     |   19.97 |  18.09 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60)     |   35.02 |  31.49 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120)    |   49.64 |  48.23 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 30)     |   20.85 |  19.04 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 60)     |   35.64 |  31.89 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 120)    |   50.68 |  48.2  |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30)  |   20.67 |  18.9  |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60)  |   35.31 |  31.53 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120) |   50.56 |  48.04 |
| ('native15-real__lgbm__C0_cgm_only', 30)               |   19.82 |  18.8  |
| ('native15-real__lgbm__C0_cgm_only', 60)               |   35.37 |  32.77 |
| ('native15-real__lgbm__C0_cgm_only', 120)              |   53.32 |  50.8  |
| ('native15-real__lgbm_local__C0_cgm_only', 30)         |   21.28 |  19.75 |
| ('native15-real__lgbm_local__C0_cgm_only', 60)         |   36.15 |  35.57 |
| ('native15-real__lgbm_local__C0_cgm_only', 120)        |   53.13 |  56.14 |
| ('native15-real__nhits__C0_cgm_only', 30)              |   21.76 |  20.47 |
| ('native15-real__nhits__C0_cgm_only', 60)              |   37.46 |  34.27 |
| ('native15-real__nhits__C0_cgm_only', 120)             |   53.4  |  51.89 |
| ('native15-real__persistence__C0_cgm_only', 30)        |   24.07 |  21.98 |
| ('native15-real__persistence__C0_cgm_only', 60)        |   40.56 |  36.77 |
| ('native15-real__persistence__C0_cgm_only', 120)       |   60.03 |  56.36 |
| ('native15-real__timesfm25__C0_cgm_only', 30)          |   19.66 |  17.97 |
| ('native15-real__timesfm25__C0_cgm_only', 60)          |   35.67 |  31.73 |
| ('native15-real__timesfm25__C0_cgm_only', 120)         |   51.96 |  49.22 |

## 90% interval coverage / width
|                                                                                  |   coverage |   width |
|:---------------------------------------------------------------------------------|-----------:|--------:|
| ('native15-real__arima__C0_cgm_only', 30, 'aci', 'all')                          |      0.923 |  69.367 |
| ('native15-real__arima__C0_cgm_only', 30, 'aci', 'low')                          |      0.936 |  70.387 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr', 'all')                          |      0.917 |  66.823 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr', 'low')                          |      0.929 |  64.967 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr_pooled', 'all')                   |      0.904 |  63.368 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr_pooled', 'low')                   |      0.916 |  64.651 |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_cqr', 'all')                 |      0.917 |  68.831 |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_cqr', 'low')                 |      0.929 |  65.227 |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_pooled', 'all')              |      0.905 |  63.88  |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_pooled', 'low')              |      0.938 |  69.789 |
| ('native15-real__arima__C0_cgm_only', 30, 'raw', 'all')                          |      0.922 |  69.786 |
| ('native15-real__arima__C0_cgm_only', 30, 'raw', 'low')                          |      0.94  |  71.069 |
| ('native15-real__arima__C0_cgm_only', 60, 'aci', 'all')                          |      0.919 | 124.369 |
| ('native15-real__arima__C0_cgm_only', 60, 'aci', 'low')                          |      0.919 | 126.662 |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr', 'all')                          |      0.913 | 123.005 |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr', 'low')                          |      0.924 | 123.87  |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr_pooled', 'all')                   |      0.909 | 118.74  |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr_pooled', 'low')                   |      0.909 | 121.702 |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_cqr', 'all')                 |      0.914 | 122.699 |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_cqr', 'low')                 |      0.926 | 124.63  |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_pooled', 'all')              |      0.915 | 120.016 |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_pooled', 'low')              |      0.952 | 136.119 |
| ('native15-real__arima__C0_cgm_only', 60, 'raw', 'all')                          |      0.921 | 125.048 |
| ('native15-real__arima__C0_cgm_only', 60, 'raw', 'low')                          |      0.925 | 128.009 |
| ('native15-real__arima__C0_cgm_only', 120, 'aci', 'all')                         |      0.914 | 197.883 |
| ('native15-real__arima__C0_cgm_only', 120, 'aci', 'low')                         |      0.916 | 203.894 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr', 'all')                         |      0.906 | 193.963 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr', 'low')                         |      0.906 | 195.071 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr_pooled', 'all')                  |      0.902 | 188.572 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr_pooled', 'low')                  |      0.907 | 195.552 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_cqr', 'all')                |      0.907 | 199.468 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_cqr', 'low')                |      0.906 | 195.545 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_pooled', 'all')             |      0.907 | 188.845 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_pooled', 'low')             |      0.928 | 212.289 |
| ('native15-real__arima__C0_cgm_only', 120, 'raw', 'all')                         |      0.914 | 198.346 |
| ('native15-real__arima__C0_cgm_only', 120, 'raw', 'low')                         |      0.916 | 205.325 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'aci', 'all')                       |      0.881 |  57.869 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'aci', 'low')                       |      0.886 |  47.953 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr', 'all')                       |      0.892 |  62.847 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr', 'low')                       |      0.881 |  51.714 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr_pooled', 'all')                |      0.895 |  59.413 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr_pooled', 'low')                |      0.908 |  49.706 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'all')              |      0.896 |  64.211 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'low')              |      0.881 |  51.757 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_pooled', 'all')           |      0.896 |  59.084 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_pooled', 'low')           |      0.94  |  53.897 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'raw', 'all')                       |      0.874 |  55.316 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'raw', 'low')                       |      0.883 |  45.61  |
| ('native15-real__chronos2__C0_cgm_only', 60, 'aci', 'all')                       |      0.878 |  99.535 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'aci', 'low')                       |      0.867 |  81.52  |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr', 'all')                       |      0.912 | 111.023 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr', 'low')                       |      0.903 |  89.963 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr_pooled', 'all')                |      0.906 | 106.137 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr_pooled', 'low')                |      0.894 |  88.299 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'all')              |      0.907 | 110.854 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'low')              |      0.903 |  90.085 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_pooled', 'all')           |      0.903 | 106.496 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_pooled', 'low')           |      0.926 |  99.198 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'raw', 'all')                       |      0.869 |  95.774 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'raw', 'low')                       |      0.858 |  77.935 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'aci', 'all')                      |      0.875 | 153.925 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'aci', 'low')                      |      0.88  | 136.938 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr', 'all')                      |      0.898 | 165.322 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr', 'low')                      |      0.898 | 143.87  |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr_pooled', 'all')               |      0.88  | 155.463 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr_pooled', 'low')               |      0.887 | 138.264 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'all')             |      0.903 | 169.848 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'low')             |      0.896 | 143.747 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_pooled', 'all')          |      0.885 | 156.086 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_pooled', 'low')          |      0.906 | 143.462 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'raw', 'all')                      |      0.867 | 150.358 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'raw', 'low')                      |      0.871 | 133.159 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'aci', 'all')                 |      0.877 |  54.845 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'aci', 'low')                 |      0.822 |  43.056 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr', 'all')                 |      0.899 |  59.484 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr', 'low')                 |      0.858 |  46.323 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr_pooled', 'all')          |      0.886 |  56.201 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr_pooled', 'low')          |      0.859 |  43.721 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_cqr', 'all')        |      0.899 |  60.509 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_cqr', 'low')        |      0.858 |  46.477 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_pooled', 'all')     |      0.902 |  57.621 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_pooled', 'low')     |      0.908 |  48.289 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'raw', 'all')                 |      0.867 |  52.33  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'raw', 'low')                 |      0.808 |  39.85  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'aci', 'all')                 |      0.885 |  95.286 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'aci', 'low')                 |      0.872 |  74.081 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr', 'all')                 |      0.909 | 105.661 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr', 'low')                 |      0.895 |  84.873 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr_pooled', 'all')          |      0.897 |  98.298 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr_pooled', 'low')          |      0.893 |  77.202 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_cqr', 'all')        |      0.909 | 106.844 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_cqr', 'low')        |      0.895 |  85.21  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_pooled', 'all')     |      0.901 |  98.636 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_pooled', 'low')     |      0.908 |  80.094 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'raw', 'all')                 |      0.877 |  92.387 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'raw', 'low')                 |      0.852 |  71.292 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'aci', 'all')                |      0.89  | 145.305 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'aci', 'low')                |      0.897 | 126.014 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr', 'all')                |      0.906 | 159.657 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr', 'low')                |      0.917 | 139.513 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr_pooled', 'all')         |      0.896 | 147.333 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr_pooled', 'low')         |      0.911 | 128.049 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_cqr', 'all')       |      0.915 | 164.138 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_cqr', 'low')       |      0.917 | 139.513 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_pooled', 'all')    |      0.892 | 148.661 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_pooled', 'low')    |      0.873 | 121.291 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'raw', 'all')                |      0.885 | 143.859 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'raw', 'low')                |      0.895 | 124.575 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 30, 'aci', 'all')                 |      0.887 |  61.116 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 30, 'aci', 'low')                 |      0.895 |  58.717 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 30, 'cqr', 'all')                 |      0.875 |  63.654 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 30, 'cqr', 'low')                 |      0.869 |  59.495 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 30, 'cqr_pooled', 'all')          |      0.892 |  61.652 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 30, 'cqr_pooled', 'low')          |      0.912 |  59.192 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 30, 'mondrian_cqr', 'all')        |      0.876 |  66.429 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 30, 'mondrian_cqr', 'low')        |      0.869 |  59.786 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 30, 'mondrian_pooled', 'all')     |      0.888 |  61.198 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 30, 'mondrian_pooled', 'low')     |      0.905 |  58.964 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 30, 'raw', 'all')                 |      0.876 |  59.128 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 30, 'raw', 'low')                 |      0.88  |  56.668 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 60, 'aci', 'all')                 |      0.876 | 100.13  |
| ('native15-real__chronos2_ft500__C0_cgm_only', 60, 'aci', 'low')                 |      0.871 |  91.77  |
| ('native15-real__chronos2_ft500__C0_cgm_only', 60, 'cqr', 'all')                 |      0.899 | 106.546 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 60, 'cqr', 'low')                 |      0.887 |  95.787 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 60, 'cqr_pooled', 'all')          |      0.895 | 102.644 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 60, 'cqr_pooled', 'low')          |      0.904 |  94.416 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 60, 'mondrian_cqr', 'all')        |      0.908 | 109.773 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 60, 'mondrian_cqr', 'low')        |      0.887 |  95.784 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 60, 'mondrian_pooled', 'all')     |      0.896 | 103.737 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 60, 'mondrian_pooled', 'low')     |      0.895 |  92.253 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 60, 'raw', 'all')                 |      0.868 |  96.188 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 60, 'raw', 'low')                 |      0.859 |  87.961 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 120, 'aci', 'all')                |      0.881 | 151.143 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 120, 'aci', 'low')                |      0.891 | 143.569 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 120, 'cqr', 'all')                |      0.896 | 162.341 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 120, 'cqr', 'low')                |      0.902 | 153.392 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 120, 'cqr_pooled', 'all')         |      0.885 | 152.363 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 120, 'cqr_pooled', 'low')         |      0.904 | 144     |
| ('native15-real__chronos2_ft500__C0_cgm_only', 120, 'mondrian_cqr', 'all')       |      0.9   | 168.576 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 120, 'mondrian_cqr', 'low')       |      0.902 | 153.03  |
| ('native15-real__chronos2_ft500__C0_cgm_only', 120, 'mondrian_pooled', 'all')    |      0.886 | 153.926 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 120, 'mondrian_pooled', 'low')    |      0.885 | 138.779 |
| ('native15-real__chronos2_ft500__C0_cgm_only', 120, 'raw', 'all')                |      0.874 | 148.17  |
| ('native15-real__chronos2_ft500__C0_cgm_only', 120, 'raw', 'low')                |      0.888 | 139.807 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'aci', 'all')              |      0.892 |  63.289 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'aci', 'low')              |      0.883 |  61.738 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'cqr', 'all')              |      0.905 |  66.681 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'cqr', 'low')              |      0.911 |  64.674 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'cqr_pooled', 'all')       |      0.905 |  65.289 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'cqr_pooled', 'low')       |      0.923 |  63.515 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'mondrian_cqr', 'all')     |      0.909 |  68.563 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'mondrian_cqr', 'low')     |      0.911 |  64.625 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'mondrian_pooled', 'all')  |      0.907 |  64.882 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'mondrian_pooled', 'low')  |      0.948 |  67.548 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'raw', 'all')              |      0.889 |  61.758 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'raw', 'low')              |      0.884 |  59.983 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'aci', 'all')              |      0.885 | 103.515 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'aci', 'low')              |      0.896 |  97.02  |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'cqr', 'all')              |      0.905 | 111.186 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'cqr', 'low')              |      0.889 | 103.826 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'cqr_pooled', 'all')       |      0.905 | 107.627 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'cqr_pooled', 'low')       |      0.928 | 101.328 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'mondrian_cqr', 'all')     |      0.91  | 113.896 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'mondrian_cqr', 'low')     |      0.889 | 103.826 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'mondrian_pooled', 'all')  |      0.907 | 107.931 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'mondrian_pooled', 'low')  |      0.913 |  99.408 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'raw', 'all')              |      0.879 | 100.869 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'raw', 'low')              |      0.889 |  94.571 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'aci', 'all')             |      0.885 | 153.975 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'aci', 'low')             |      0.894 | 147.514 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'cqr', 'all')             |      0.895 | 162.593 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'cqr', 'low')             |      0.889 | 153.918 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'cqr_pooled', 'all')      |      0.895 | 157.47  |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'cqr_pooled', 'low')      |      0.911 | 150.473 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'mondrian_cqr', 'all')    |      0.902 | 169.223 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'mondrian_cqr', 'low')    |      0.886 | 153.379 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'mondrian_pooled', 'all') |      0.89  | 157.8   |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'mondrian_pooled', 'low') |      0.857 | 141.611 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'raw', 'all')             |      0.88  | 151.222 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'raw', 'low')             |      0.878 | 144.225 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'aci', 'all')                           |      0.876 |  55.758 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'aci', 'low')                           |      0.882 |  49.477 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr', 'all')                           |      0.897 |  65.452 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr', 'low')                           |      0.91  |  58.436 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr_pooled', 'all')                    |      0.91  |  62.2   |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr_pooled', 'low')                    |      0.944 |  56.471 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'all')                  |      0.899 |  66.826 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'low')                  |      0.912 |  58.689 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_pooled', 'all')               |      0.909 |  62.697 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_pooled', 'low')               |      0.935 |  54.158 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'raw', 'all')                           |      0.863 |  53.891 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'raw', 'low')                           |      0.876 |  48.162 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'aci', 'all')                           |      0.865 | 102.111 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'aci', 'low')                           |      0.84  |  95.788 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr', 'all')                           |      0.914 | 120.319 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr', 'low')                           |      0.915 | 115.018 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr_pooled', 'all')                    |      0.903 | 113.056 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr_pooled', 'low')                    |      0.937 | 107.257 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'all')                  |      0.918 | 122.739 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'low')                  |      0.917 | 115.089 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_pooled', 'all')               |      0.911 | 115.25  |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_pooled', 'low')               |      0.927 | 102.247 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'raw', 'all')                           |      0.852 |  98.193 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'raw', 'low')                           |      0.832 |  92.394 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'aci', 'all')                          |      0.854 | 155.01  |
| ('native15-real__lgbm__C0_cgm_only', 120, 'aci', 'low')                          |      0.842 | 144.718 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr', 'all')                          |      0.911 | 176.777 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr', 'low')                          |      0.917 | 163.678 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr_pooled', 'all')                   |      0.906 | 172.612 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr_pooled', 'low')                   |      0.934 | 162.413 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'all')                 |      0.918 | 183.07  |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'low')                 |      0.917 | 163.541 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_pooled', 'all')              |      0.895 | 171.544 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_pooled', 'low')              |      0.886 | 151.868 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'raw', 'all')                          |      0.841 | 150.783 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'raw', 'low')                          |      0.815 | 140.584 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'aci', 'all')                     |      0.83  |  52.775 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'aci', 'low')                     |      0.876 |  54.797 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr', 'all')                     |      0.906 |  68.991 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr', 'low')                     |      0.954 |  70.298 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr_pooled', 'all')              |      0.9   |  64.685 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr_pooled', 'low')              |      0.946 |  66.764 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_cqr', 'all')            |      0.918 |  72.222 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_cqr', 'low')            |      0.954 |  70.319 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_pooled', 'all')         |      0.9   |  64.829 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_pooled', 'low')         |      0.917 |  58.737 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'raw', 'all')                     |      0.797 |  48.246 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'raw', 'low')                     |      0.846 |  50.326 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'aci', 'all')                     |      0.812 |  91.824 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'aci', 'low')                     |      0.851 |  95.22  |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr', 'all')                     |      0.909 | 122.039 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr', 'low')                     |      0.943 | 122.772 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr_pooled', 'all')              |      0.898 | 117.767 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr_pooled', 'low')              |      0.958 | 120.894 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_cqr', 'all')            |      0.912 | 126.782 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_cqr', 'low')            |      0.943 | 122.772 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_pooled', 'all')         |      0.901 | 117.226 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_pooled', 'low')         |      0.913 | 106.489 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'raw', 'all')                     |      0.774 |  83.419 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'raw', 'low')                     |      0.815 |  86.546 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'aci', 'all')                    |      0.789 | 132.093 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'aci', 'low')                    |      0.81  | 134.501 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr', 'all')                    |      0.908 | 176.988 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr', 'low')                    |      0.932 | 172.364 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr_pooled', 'all')             |      0.906 | 173.323 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr_pooled', 'low')             |      0.961 | 176.754 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_cqr', 'all')           |      0.913 | 182.246 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_cqr', 'low')           |      0.932 | 171.582 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_pooled', 'all')        |      0.899 | 171.937 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_pooled', 'low')        |      0.901 | 152.109 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'raw', 'all')                    |      0.721 | 118.653 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'raw', 'low')                    |      0.725 | 122.085 |
| ('native15-real__nhits__C0_cgm_only', 30, 'aci', 'all')                          |      0.891 |  67.815 |
| ('native15-real__nhits__C0_cgm_only', 30, 'aci', 'low')                          |      0.907 |  63.415 |
| ('native15-real__nhits__C0_cgm_only', 30, 'cqr', 'all')                          |      0.898 |  72.851 |
| ('native15-real__nhits__C0_cgm_only', 30, 'cqr', 'low')                          |      0.92  |  68.235 |
| ('native15-real__nhits__C0_cgm_only', 30, 'cqr_pooled', 'all')                   |      0.9   |  69.504 |
| ('native15-real__nhits__C0_cgm_only', 30, 'cqr_pooled', 'low')                   |      0.93  |  65.39  |
| ('native15-real__nhits__C0_cgm_only', 30, 'mondrian_cqr', 'all')                 |      0.902 |  74.863 |
| ('native15-real__nhits__C0_cgm_only', 30, 'mondrian_cqr', 'low')                 |      0.92  |  68.03  |
| ('native15-real__nhits__C0_cgm_only', 30, 'mondrian_pooled', 'all')              |      0.899 |  69.073 |
| ('native15-real__nhits__C0_cgm_only', 30, 'mondrian_pooled', 'low')              |      0.902 |  60.657 |
| ('native15-real__nhits__C0_cgm_only', 30, 'raw', 'all')                          |      0.89  |  66.331 |
| ('native15-real__nhits__C0_cgm_only', 30, 'raw', 'low')                          |      0.91  |  62.217 |
| ('native15-real__nhits__C0_cgm_only', 60, 'aci', 'all')                          |      0.871 | 111.463 |
| ('native15-real__nhits__C0_cgm_only', 60, 'aci', 'low')                          |      0.887 | 110.696 |
| ('native15-real__nhits__C0_cgm_only', 60, 'cqr', 'all')                          |      0.891 | 122.666 |
| ('native15-real__nhits__C0_cgm_only', 60, 'cqr', 'low')                          |      0.897 | 116.682 |
| ('native15-real__nhits__C0_cgm_only', 60, 'cqr_pooled', 'all')                   |      0.887 | 117.443 |
| ('native15-real__nhits__C0_cgm_only', 60, 'cqr_pooled', 'low')                   |      0.901 | 116.322 |
| ('native15-real__nhits__C0_cgm_only', 60, 'mondrian_cqr', 'all')                 |      0.897 | 126.232 |
| ('native15-real__nhits__C0_cgm_only', 60, 'mondrian_cqr', 'low')                 |      0.893 | 115.709 |
| ('native15-real__nhits__C0_cgm_only', 60, 'mondrian_pooled', 'all')              |      0.892 | 119.373 |
| ('native15-real__nhits__C0_cgm_only', 60, 'mondrian_pooled', 'low')              |      0.866 | 103.717 |
| ('native15-real__nhits__C0_cgm_only', 60, 'raw', 'all')                          |      0.862 | 108.471 |
| ('native15-real__nhits__C0_cgm_only', 60, 'raw', 'low')                          |      0.876 | 107.351 |
| ('native15-real__nhits__C0_cgm_only', 120, 'aci', 'all')                         |      0.869 | 156.869 |
| ('native15-real__nhits__C0_cgm_only', 120, 'aci', 'low')                         |      0.887 | 154.849 |
| ('native15-real__nhits__C0_cgm_only', 120, 'cqr', 'all')                         |      0.905 | 178.234 |
| ('native15-real__nhits__C0_cgm_only', 120, 'cqr', 'low')                         |      0.926 | 165.026 |
| ('native15-real__nhits__C0_cgm_only', 120, 'cqr_pooled', 'all')                  |      0.894 | 167.034 |
| ('native15-real__nhits__C0_cgm_only', 120, 'cqr_pooled', 'low')                  |      0.903 | 163.836 |
| ('native15-real__nhits__C0_cgm_only', 120, 'mondrian_cqr', 'all')                |      0.908 | 183.688 |
| ('native15-real__nhits__C0_cgm_only', 120, 'mondrian_cqr', 'low')                |      0.923 | 164.17  |
| ('native15-real__nhits__C0_cgm_only', 120, 'mondrian_pooled', 'all')             |      0.889 | 168.122 |
| ('native15-real__nhits__C0_cgm_only', 120, 'mondrian_pooled', 'low')             |      0.856 | 142.389 |
| ('native15-real__nhits__C0_cgm_only', 120, 'raw', 'all')                         |      0.861 | 153.502 |
| ('native15-real__nhits__C0_cgm_only', 120, 'raw', 'low')                         |      0.881 | 150.304 |
| ('native15-real__persistence__C0_cgm_only', 30, 'aci', 'all')                    |      0.922 |  83.325 |
| ('native15-real__persistence__C0_cgm_only', 30, 'aci', 'low')                    |      0.961 |  85.294 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr', 'all')                    |      0.917 |  83.548 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr', 'low')                    |      0.957 |  81.682 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr_pooled', 'all')             |      0.923 |  84.006 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr_pooled', 'low')             |      0.957 |  86.32  |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'all')           |      0.923 |  86.655 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'low')           |      0.957 |  81.446 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_pooled', 'all')        |      0.925 |  83.707 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_pooled', 'low')        |      0.951 |  72.32  |
| ('native15-real__persistence__C0_cgm_only', 30, 'raw', 'all')                    |      0.923 |  84.006 |
| ('native15-real__persistence__C0_cgm_only', 30, 'raw', 'low')                    |      0.957 |  86.32  |
| ('native15-real__persistence__C0_cgm_only', 60, 'aci', 'all')                    |      0.917 | 138.51  |
| ('native15-real__persistence__C0_cgm_only', 60, 'aci', 'low')                    |      0.944 | 141.714 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr', 'all')                    |      0.911 | 137.832 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr', 'low')                    |      0.939 | 138.447 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr_pooled', 'all')             |      0.912 | 135.474 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr_pooled', 'low')             |      0.937 | 139.433 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'all')           |      0.912 | 140.043 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'low')           |      0.939 | 139.211 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_pooled', 'all')        |      0.911 | 134.177 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_pooled', 'low')        |      0.935 | 133.433 |
| ('native15-real__persistence__C0_cgm_only', 60, 'raw', 'all')                    |      0.919 | 139.474 |
| ('native15-real__persistence__C0_cgm_only', 60, 'raw', 'low')                    |      0.948 | 143.433 |
| ('native15-real__persistence__C0_cgm_only', 120, 'aci', 'all')                   |      0.914 | 209.835 |
| ('native15-real__persistence__C0_cgm_only', 120, 'aci', 'low')                   |      0.93  | 217.342 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr', 'all')                   |      0.915 | 209.663 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr', 'low')                   |      0.931 | 206.136 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr_pooled', 'all')            |      0.906 | 203.775 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr_pooled', 'low')            |      0.927 | 211.865 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'all')          |      0.914 | 209.834 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'low')          |      0.933 | 206.747 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_pooled', 'all')       |      0.914 | 207.213 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_pooled', 'low')       |      0.934 | 221.865 |
| ('native15-real__persistence__C0_cgm_only', 120, 'raw', 'all')                   |      0.915 | 209.775 |
| ('native15-real__persistence__C0_cgm_only', 120, 'raw', 'low')                   |      0.934 | 217.865 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'aci', 'all')                      |      0.889 |  52.287 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'aci', 'low')                      |      0.905 |  45.146 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr', 'all')                      |      0.909 |  61.339 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr', 'low')                      |      0.91  |  51.783 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr_pooled', 'all')               |      0.909 |  57.408 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr_pooled', 'low')               |      0.93  |  50.308 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_cqr', 'all')             |      0.912 |  62.838 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_cqr', 'low')             |      0.912 |  51.997 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_pooled', 'all')          |      0.911 |  58.042 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_pooled', 'low')          |      0.943 |  54.127 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'raw', 'all')                      |      0.887 |  52.106 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'raw', 'low')                      |      0.905 |  45.006 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'aci', 'all')                      |      0.852 |  86.396 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'aci', 'low')                      |      0.86  |  76.769 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr', 'all')                      |      0.917 | 110.923 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr', 'low')                      |      0.907 | 100.067 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr_pooled', 'all')               |      0.903 | 105.007 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr_pooled', 'low')               |      0.907 |  95.516 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_cqr', 'all')             |      0.917 | 112.442 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_cqr', 'low')             |      0.909 | 100.743 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_pooled', 'all')          |      0.901 | 105.332 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_pooled', 'low')          |      0.907 |  96.044 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'raw', 'all')                      |      0.849 |  85.499 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'raw', 'low')                      |      0.856 |  76.008 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'aci', 'all')                     |      0.835 | 129.609 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'aci', 'low')                     |      0.844 | 118.937 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr', 'all')                     |      0.913 | 169.216 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr', 'low')                     |      0.905 | 155.978 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr_pooled', 'all')              |      0.896 | 157.653 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr_pooled', 'low')              |      0.888 | 147.032 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_cqr', 'all')            |      0.914 | 172.791 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_cqr', 'low')            |      0.909 | 156.395 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_pooled', 'all')         |      0.893 | 156.727 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_pooled', 'low')         |      0.896 | 154.451 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'raw', 'all')                     |      0.833 | 128.327 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'raw', 'low')                     |      0.844 | 117.706 |

## Hypoglycemia onset risk
|   auroc |   auprc |   brier |   ece |   prevalence | run                                           |   window_min | recalibrated   |
|--------:|--------:|--------:|------:|-------------:|:----------------------------------------------|-------------:|:---------------|
|   0.851 |   0.186 |   0.045 | 0.006 |        0.053 | native15-real__arima__C0_cgm_only             |           60 | True           |
|   0.853 |   0.187 |   0.045 | 0.005 |        0.053 | native15-real__chronos2__C0_cgm_only          |           60 | True           |
|   0.861 |   0.183 |   0.044 | 0.007 |        0.053 | native15-real__chronos2_ctx7d__C0_cgm_only    |           60 | True           |
|   0.854 |   0.184 |   0.045 | 0.002 |        0.053 | native15-real__chronos2_ft500__C0_cgm_only    |           60 | True           |
|   0.841 |   0.173 |   0.045 | 0.002 |        0.053 | native15-real__chronos2_ftlpo500__C0_cgm_only |           60 | True           |
|   0.859 |   0.192 |   0.044 | 0.002 |        0.053 | native15-real__lgbm__C0_cgm_only              |           60 | True           |
|   0.854 |   0.177 |   0.045 | 0.01  |        0.053 | native15-real__lgbm_local__C0_cgm_only        |           60 | True           |
|   0.838 |   0.173 |   0.045 | 0.005 |        0.053 | native15-real__nhits__C0_cgm_only             |           60 | True           |
|   0.826 |   0.165 |   0.046 | 0.005 |        0.053 | native15-real__persistence__C0_cgm_only       |           60 | True           |
|   0.864 |   0.186 |   0.045 | 0.005 |        0.053 | native15-real__timesfm25__C0_cgm_only         |           60 | True           |

## Alarms (event level)
| run                                           |   sensitivity |   false_alarms_per_day |   median_lead_min |
|:----------------------------------------------|--------------:|-----------------------:|------------------:|
| native15-real__arima__C0_cgm_only             |          0.75 |                   4.21 |             33.07 |
| native15-real__chronos2__C0_cgm_only          |          0.8  |                   5.06 |             34.77 |
| native15-real__chronos2_ctx7d__C0_cgm_only    |          0.79 |                   3.98 |             33.07 |
| native15-real__chronos2_ft500__C0_cgm_only    |          0.79 |                   4.55 |             34.43 |
| native15-real__chronos2_ftlpo500__C0_cgm_only |          0.78 |                   5.2  |             33.93 |
| native15-real__lgbm__C0_cgm_only              |          0.85 |                   6.54 |             34.57 |
| native15-real__lgbm_local__C0_cgm_only        |          0.87 |                   5.23 |             34.57 |
| native15-real__nhits__C0_cgm_only             |          0.81 |                   5.72 |             34.09 |
| native15-real__persistence__C0_cgm_only       |          0.77 |                   5.01 |             33.07 |
| native15-real__timesfm25__C0_cgm_only         |          0.79 |                   4.57 |             33.07 |

## Error grids (% of points)
| run                                           |   horizon_min |   clarke_zA |   clarke_zB |   clarke_zC |   clarke_zD |   clarke_zE |   parkes_zA |   parkes_zB |   parkes_zC |   parkes_zD |   parkes_zE |
|:----------------------------------------------|--------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|
| native15-real__arima__C0_cgm_only             |            30 |        87.4 |        11.5 |         0.1 |         1   |         0   |        89.6 |         9.9 |         0.5 |         0   |           0 |
| native15-real__arima__C0_cgm_only             |            60 |        68.5 |        26.3 |         0.6 |         4.2 |         0.4 |        73.1 |        23.4 |         3.3 |         0.2 |           0 |
| native15-real__arima__C0_cgm_only             |           120 |        48.9 |        40.6 |         2.9 |         6.6 |         1.1 |        52.3 |        38   |         8.6 |         1.1 |           0 |
| native15-real__chronos2__C0_cgm_only          |            30 |        86.5 |        12.6 |         0   |         1   |         0   |        88.9 |        10.5 |         0.6 |         0   |           0 |
| native15-real__chronos2__C0_cgm_only          |            60 |        68.6 |        26.6 |         0.4 |         4.1 |         0.3 |        72.6 |        24   |         3.2 |         0.2 |           0 |
| native15-real__chronos2__C0_cgm_only          |           120 |        50.7 |        39.3 |         1.8 |         7.3 |         0.9 |        54.3 |        36.3 |         8.3 |         1.1 |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only    |            30 |        87   |        11.8 |         0   |         1.2 |         0   |        89.4 |        10.1 |         0.5 |         0   |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only    |            60 |        70.6 |        24.8 |         0.3 |         4.1 |         0.2 |        73.6 |        23.4 |         2.7 |         0.2 |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only    |           120 |        52.3 |        37.5 |         1.4 |         8.2 |         0.6 |        55   |        35.9 |         8.2 |         0.9 |           0 |
| native15-real__chronos2_ft500__C0_cgm_only    |            30 |        86.3 |        11.9 |         0   |         1.8 |         0   |        88.5 |        10.9 |         0.6 |         0   |           0 |
| native15-real__chronos2_ft500__C0_cgm_only    |            60 |        70.7 |        23.6 |         0.2 |         5.2 |         0.2 |        72.9 |        24   |         2.9 |         0.2 |           0 |
| native15-real__chronos2_ft500__C0_cgm_only    |           120 |        50.1 |        39   |         1.1 |         9.4 |         0.4 |        52.2 |        37.8 |         9.3 |         0.7 |           0 |
| native15-real__chronos2_ftlpo500__C0_cgm_only |            30 |        86.9 |        11   |         0   |         2.1 |         0   |        88.6 |        10.9 |         0.5 |         0   |           0 |
| native15-real__chronos2_ftlpo500__C0_cgm_only |            60 |        71   |        23.4 |         0.3 |         5.1 |         0.2 |        73.1 |        23.4 |         3.3 |         0.2 |           0 |
| native15-real__chronos2_ftlpo500__C0_cgm_only |           120 |        50.5 |        38.6 |         1.1 |         9.4 |         0.4 |        52.3 |        37.4 |         9.1 |         1.1 |           0 |
| native15-real__lgbm__C0_cgm_only              |            30 |        87.7 |        10.6 |         0.1 |         1.7 |         0   |        89.5 |        10   |         0.5 |         0   |           0 |
| native15-real__lgbm__C0_cgm_only              |            60 |        69.1 |        23.9 |         0.3 |         6.5 |         0.1 |        72.5 |        23.9 |         3.4 |         0.2 |           0 |
| native15-real__lgbm__C0_cgm_only              |           120 |        47   |        39.8 |         0.9 |        11.9 |         0.4 |        49   |        38.7 |        11.4 |         0.9 |           0 |
| native15-real__lgbm_local__C0_cgm_only        |            30 |        84.9 |        12.9 |         0   |         2.2 |         0   |        87.7 |        11.5 |         0.8 |         0   |           0 |
| native15-real__lgbm_local__C0_cgm_only        |            60 |        65.3 |        27.8 |         0.4 |         6.4 |         0.1 |        68.3 |        26.9 |         4.6 |         0.2 |           0 |
| native15-real__lgbm_local__C0_cgm_only        |           120 |        45.1 |        41.5 |         1.5 |        11.2 |         0.7 |        46.9 |        39.5 |        11.4 |         2.2 |           0 |
| native15-real__nhits__C0_cgm_only             |            30 |        83.8 |        14.3 |         0   |         1.9 |         0   |        86.6 |        12.9 |         0.5 |         0   |           0 |
| native15-real__nhits__C0_cgm_only             |            60 |        67.8 |        26.3 |         0.5 |         5.2 |         0.2 |        70.4 |        25.5 |         3.9 |         0.2 |           0 |
| native15-real__nhits__C0_cgm_only             |           120 |        47.4 |        41   |         1.3 |         9.8 |         0.5 |        49.9 |        38.3 |        10.6 |         1.1 |           0 |
| native15-real__persistence__C0_cgm_only       |            30 |        82.2 |        16.3 |         0   |         1.5 |         0   |        84.2 |        15.1 |         0.7 |         0   |           0 |
| native15-real__persistence__C0_cgm_only       |            60 |        65.7 |        28.9 |         0.7 |         4.2 |         0.4 |        67.1 |        29.1 |         3.6 |         0.2 |           0 |
| native15-real__persistence__C0_cgm_only       |           120 |        48.2 |        40.7 |         3   |         6.5 |         1.6 |        51.1 |        37.9 |         9.5 |         1.5 |           0 |
| native15-real__timesfm25__C0_cgm_only         |            30 |        87.7 |        10.9 |         0   |         1.4 |         0   |        89.9 |         9.7 |         0.5 |         0   |           0 |
| native15-real__timesfm25__C0_cgm_only         |            60 |        69.9 |        25.1 |         0.3 |         4.3 |         0.3 |        73.4 |        23.4 |         3   |         0.2 |           0 |
| native15-real__timesfm25__C0_cgm_only         |           120 |        51.8 |        38.4 |         1.4 |         7.6 |         0.7 |        53.7 |        36.5 |         8.9 |         0.9 |           0 |

## Runtime
| run                                           |   ms_per_forecast |
|:----------------------------------------------|------------------:|
| native15-real__arima__C0_cgm_only             |              4.25 |
| native15-real__chronos2__C0_cgm_only          |             17.47 |
| native15-real__chronos2_ctx7d__C0_cgm_only    |             50.87 |
| native15-real__chronos2_ft500__C0_cgm_only    |             28.62 |
| native15-real__chronos2_ftlpo500__C0_cgm_only |             31.89 |
| native15-real__lgbm__C0_cgm_only              |              0.52 |
| native15-real__lgbm_local__C0_cgm_only        |              0.34 |
| native15-real__nhits__C0_cgm_only             |              0.04 |
| native15-real__persistence__C0_cgm_only       |              0    |
| native15-real__timesfm25__C0_cgm_only         |             82.03 |
