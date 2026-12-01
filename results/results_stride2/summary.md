# Results summary
scoring: real readings, alpha=0.1

## Accuracy (mean over patients)
|                                                     |   rmse |   mae |   mard |   wql |
|:----------------------------------------------------|-------:|------:|-------:|------:|
| ('native15-real__arima__C0_cgm_only', 30)           |  19.67 | 13.52 |   9.88 |  7.58 |
| ('native15-real__arima__C0_cgm_only', 60)           |  35.15 | 25.22 |  18.68 | 13.58 |
| ('native15-real__arima__C0_cgm_only', 120)          |  54.92 | 41.13 |  31.65 | 21.27 |
| ('native15-real__chronos2__C0_cgm_only', 30)        |  19.91 | 13.82 |  10.14 |  7.23 |
| ('native15-real__chronos2__C0_cgm_only', 60)        |  34.49 | 24.85 |  18.48 | 12.69 |
| ('native15-real__chronos2__C0_cgm_only', 120)       |  52.37 | 39.49 |  30.51 | 19.49 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30)  |  19.22 | 13.29 |   9.82 |  6.89 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60)  |  33.03 | 23.69 |  17.65 | 11.96 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120) |  49    | 36.98 |  28.81 | 17.88 |
| ('native15-real__lgbm__C0_cgm_only', 30)            |  19.7  | 13.59 |  10.03 |  7.16 |
| ('native15-real__lgbm__C0_cgm_only', 60)            |  34    | 24.65 |  18.74 | 12.8  |
| ('native15-real__lgbm__C0_cgm_only', 120)           |  51.83 | 40.13 |  31.65 | 19.82 |
| ('native15-real__lgbm__C2_physio_past', 30)         |  19.66 | 13.53 |  10.01 |  7.06 |
| ('native15-real__lgbm__C2_physio_past', 60)         |  34.01 | 24.78 |  19.07 | 12.67 |
| ('native15-real__lgbm__C2_physio_past', 120)        |  51.66 | 40    |  31.46 | 19.87 |
| ('native15-real__lgbm__C4_announced', 30)           |  19.63 | 13.67 |  10.18 |  7.08 |
| ('native15-real__lgbm__C4_announced', 60)           |  33.93 | 24.9  |  19.12 | 12.65 |
| ('native15-real__lgbm__C4_announced', 120)          |  52.03 | 40.53 |  32.05 | 19.82 |
| ('native15-real__lgbm_local__C0_cgm_only', 30)      |  20.47 | 14.59 |  10.85 |  7.8  |
| ('native15-real__lgbm_local__C0_cgm_only', 60)      |  35.83 | 26.74 |  20.64 | 14.03 |
| ('native15-real__lgbm_local__C0_cgm_only', 120)     |  54.76 | 43.15 |  35.67 | 22.07 |
| ('native15-real__lgbm_local__C2_physio_past', 30)   |  20.28 | 14.29 |  10.68 |  7.63 |
| ('native15-real__lgbm_local__C2_physio_past', 60)   |  35.23 | 26.32 |  20.49 | 13.48 |
| ('native15-real__lgbm_local__C2_physio_past', 120)  |  53.4  | 41.53 |  34.22 | 21.36 |
| ('native15-real__persistence__C0_cgm_only', 30)     |  23.23 | 16.36 |  11.87 |  8.86 |
| ('native15-real__persistence__C0_cgm_only', 60)     |  38.51 | 27.99 |  20.64 | 14.81 |
| ('native15-real__persistence__C0_cgm_only', 120)    |  57.82 | 43.6  |  33.17 | 22.41 |

## Accuracy by insulin delivery (CSII vs MDI)
|                                                     |   False |   True |
|:----------------------------------------------------|--------:|-------:|
| ('native15-real__arima__C0_cgm_only', 30)           |   20.41 |  19.09 |
| ('native15-real__arima__C0_cgm_only', 60)           |   37.26 |  33.49 |
| ('native15-real__arima__C0_cgm_only', 120)          |   57    |  53.29 |
| ('native15-real__chronos2__C0_cgm_only', 30)        |   21.23 |  18.87 |
| ('native15-real__chronos2__C0_cgm_only', 60)        |   36.99 |  32.53 |
| ('native15-real__chronos2__C0_cgm_only', 120)       |   53.73 |  51.3  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30)  |   20.41 |  18.28 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60)  |   35.25 |  31.29 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120) |   49.88 |  48.31 |
| ('native15-real__lgbm__C0_cgm_only', 30)            |   20.41 |  19.14 |
| ('native15-real__lgbm__C0_cgm_only', 60)            |   35.7  |  32.66 |
| ('native15-real__lgbm__C0_cgm_only', 120)           |   53    |  50.9  |
| ('native15-real__lgbm__C2_physio_past', 30)         |   20.36 |  19.1  |
| ('native15-real__lgbm__C2_physio_past', 60)         |   35.12 |  33.14 |
| ('native15-real__lgbm__C2_physio_past', 120)        |   51.62 |  51.7  |
| ('native15-real__lgbm__C4_announced', 30)           |   20.38 |  19.04 |
| ('native15-real__lgbm__C4_announced', 60)           |   35.06 |  33.03 |
| ('native15-real__lgbm__C4_announced', 120)          |   52.12 |  51.96 |
| ('native15-real__lgbm_local__C0_cgm_only', 30)      |   21.31 |  19.81 |
| ('native15-real__lgbm_local__C0_cgm_only', 60)      |   36.23 |  35.53 |
| ('native15-real__lgbm_local__C0_cgm_only', 120)     |   53.17 |  56    |
| ('native15-real__lgbm_local__C2_physio_past', 30)   |   21.16 |  19.59 |
| ('native15-real__lgbm_local__C2_physio_past', 60)   |   35.9  |  34.69 |
| ('native15-real__lgbm_local__C2_physio_past', 120)  |   51.93 |  54.56 |
| ('native15-real__persistence__C0_cgm_only', 30)     |   24.54 |  22.19 |
| ('native15-real__persistence__C0_cgm_only', 60)     |   40.93 |  36.62 |
| ('native15-real__persistence__C0_cgm_only', 120)    |   59.87 |  56.21 |

## 90% interval coverage / width
|                                                                            |   coverage |   width |
|:---------------------------------------------------------------------------|-----------:|--------:|
| ('native15-real__arima__C0_cgm_only', 30, 'aci', 'all')                    |      0.919 |  69.261 |
| ('native15-real__arima__C0_cgm_only', 30, 'aci', 'low')                    |      0.919 |  71.281 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr', 'all')                    |      0.907 |  63.882 |
| ('native15-real__arima__C0_cgm_only', 30, 'cqr', 'low')                    |      0.887 |  66.428 |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_cqr', 'all')           |      0.905 |  65.548 |
| ('native15-real__arima__C0_cgm_only', 30, 'mondrian_cqr', 'low')           |      0.886 |  70.051 |
| ('native15-real__arima__C0_cgm_only', 30, 'raw', 'all')                    |      0.918 |  69.786 |
| ('native15-real__arima__C0_cgm_only', 30, 'raw', 'low')                    |      0.919 |  71.754 |
| ('native15-real__arima__C0_cgm_only', 60, 'aci', 'all')                    |      0.919 | 124.014 |
| ('native15-real__arima__C0_cgm_only', 60, 'aci', 'low')                    |      0.879 | 127.458 |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr', 'all')                    |      0.907 | 119.748 |
| ('native15-real__arima__C0_cgm_only', 60, 'cqr', 'low')                    |      0.871 | 123.833 |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_cqr', 'all')           |      0.907 | 121.587 |
| ('native15-real__arima__C0_cgm_only', 60, 'mondrian_cqr', 'low')           |      0.87  | 128.646 |
| ('native15-real__arima__C0_cgm_only', 60, 'raw', 'all')                    |      0.919 | 125.048 |
| ('native15-real__arima__C0_cgm_only', 60, 'raw', 'low')                    |      0.872 | 128.366 |
| ('native15-real__arima__C0_cgm_only', 120, 'aci', 'all')                   |      0.916 | 196.758 |
| ('native15-real__arima__C0_cgm_only', 120, 'aci', 'low')                   |      0.861 | 201.458 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr', 'all')                   |      0.907 | 194.381 |
| ('native15-real__arima__C0_cgm_only', 120, 'cqr', 'low')                   |      0.864 | 200.026 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_cqr', 'all')          |      0.905 | 194.985 |
| ('native15-real__arima__C0_cgm_only', 120, 'mondrian_cqr', 'low')          |      0.873 | 210.256 |
| ('native15-real__arima__C0_cgm_only', 120, 'raw', 'all')                   |      0.915 | 198.346 |
| ('native15-real__arima__C0_cgm_only', 120, 'raw', 'low')                   |      0.863 | 202.768 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'aci', 'all')                 |      0.885 |  59.525 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'aci', 'low')                 |      0.885 |  56.16  |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr', 'all')                 |      0.883 |  61.163 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr', 'low')                 |      0.874 |  57.563 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'all')        |      0.871 |  61.486 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'low')        |      0.878 |  61.404 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'raw', 'all')                 |      0.87  |  55.395 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'raw', 'low')                 |      0.871 |  51.563 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'aci', 'all')                 |      0.881 | 102.081 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'aci', 'low')                 |      0.862 |  94.936 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr', 'all')                 |      0.896 | 107.418 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr', 'low')                 |      0.878 | 100.631 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'all')        |      0.898 | 108.965 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'low')        |      0.883 | 105.393 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'raw', 'all')                 |      0.869 |  95.854 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'raw', 'low')                 |      0.851 |  88.742 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'aci', 'all')                |      0.877 | 157.667 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'aci', 'low')                |      0.853 | 156.22  |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr', 'all')                |      0.898 | 166.991 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr', 'low')                |      0.874 | 165.198 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'all')       |      0.891 | 167.534 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'low')       |      0.868 | 170.66  |
| ('native15-real__chronos2__C0_cgm_only', 120, 'raw', 'all')                |      0.867 | 150.673 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'raw', 'low')                |      0.845 | 149.298 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'aci', 'all')           |      0.883 |  56.354 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'aci', 'low')           |      0.86  |  50.025 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr', 'all')           |      0.901 |  58.097 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr', 'low')           |      0.884 |  52.045 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_cqr', 'all')  |      0.897 |  58.82  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_cqr', 'low')  |      0.889 |  57.713 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'raw', 'all')           |      0.867 |  52.287 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30, 'raw', 'low')           |      0.843 |  45.815 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'aci', 'all')           |      0.887 |  97.386 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'aci', 'low')           |      0.862 |  85.365 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr', 'all')           |      0.896 | 102.059 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr', 'low')           |      0.88  |  91.26  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_cqr', 'all')  |      0.901 | 103.632 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_cqr', 'low')  |      0.878 |  93.969 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'raw', 'all')           |      0.875 |  92.499 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60, 'raw', 'low')           |      0.848 |  81.174 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'aci', 'all')          |      0.886 | 147.57  |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'aci', 'low')          |      0.875 | 140.112 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr', 'all')          |      0.892 | 154.566 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr', 'low')          |      0.871 | 147.146 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_cqr', 'all') |      0.892 | 157.181 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_cqr', 'low') |      0.866 | 147.917 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'raw', 'all')          |      0.881 | 144.056 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120, 'raw', 'low')          |      0.868 | 136.177 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'aci', 'all')                     |      0.881 |  57.146 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'aci', 'low')                     |      0.874 |  53.185 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr', 'all')                     |      0.888 |  62.405 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr', 'low')                     |      0.884 |  60.772 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'all')            |      0.896 |  65.176 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'low')            |      0.886 |  61.225 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'raw', 'all')                     |      0.861 |  53.767 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'raw', 'low')                     |      0.857 |  50.322 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'aci', 'all')                     |      0.869 | 105.383 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'aci', 'low')                     |      0.851 | 100.741 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr', 'all')                     |      0.899 | 115.394 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr', 'low')                     |      0.896 | 115.149 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'all')            |      0.907 | 118.449 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'low')            |      0.885 | 109.895 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'raw', 'all')                     |      0.85  |  98.238 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'raw', 'low')                     |      0.835 |  95.134 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'aci', 'all')                    |      0.86  | 158.239 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'aci', 'low')                    |      0.836 | 149.087 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr', 'all')                    |      0.899 | 174.781 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr', 'low')                    |      0.879 | 170.05  |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'all')           |      0.9   | 179.616 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'low')           |      0.875 | 168.458 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'raw', 'all')                    |      0.838 | 150.696 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'raw', 'low')                    |      0.797 | 142.119 |
| ('native15-real__lgbm__C2_physio_past', 30, 'aci', 'all')                  |      0.885 |  55.786 |
| ('native15-real__lgbm__C2_physio_past', 30, 'aci', 'low')                  |      0.875 |  49.349 |
| ('native15-real__lgbm__C2_physio_past', 30, 'cqr', 'all')                  |      0.9   |  61.57  |
| ('native15-real__lgbm__C2_physio_past', 30, 'cqr', 'low')                  |      0.888 |  57.129 |
| ('native15-real__lgbm__C2_physio_past', 30, 'mondrian_cqr', 'all')         |      0.903 |  63.892 |
| ('native15-real__lgbm__C2_physio_past', 30, 'mondrian_cqr', 'low')         |      0.886 |  57.556 |
| ('native15-real__lgbm__C2_physio_past', 30, 'raw', 'all')                  |      0.873 |  53.281 |
| ('native15-real__lgbm__C2_physio_past', 30, 'raw', 'low')                  |      0.864 |  47.363 |
| ('native15-real__lgbm__C2_physio_past', 60, 'aci', 'all')                  |      0.874 | 101.454 |
| ('native15-real__lgbm__C2_physio_past', 60, 'aci', 'low')                  |      0.856 |  95.227 |
| ('native15-real__lgbm__C2_physio_past', 60, 'cqr', 'all')                  |      0.9   | 112.014 |
| ('native15-real__lgbm__C2_physio_past', 60, 'cqr', 'low')                  |      0.895 | 109.58  |
| ('native15-real__lgbm__C2_physio_past', 60, 'mondrian_cqr', 'all')         |      0.906 | 114.526 |
| ('native15-real__lgbm__C2_physio_past', 60, 'mondrian_cqr', 'low')         |      0.898 | 107.649 |
| ('native15-real__lgbm__C2_physio_past', 60, 'raw', 'all')                  |      0.854 |  95.601 |
| ('native15-real__lgbm__C2_physio_past', 60, 'raw', 'low')                  |      0.835 |  90.209 |
| ('native15-real__lgbm__C2_physio_past', 120, 'aci', 'all')                 |      0.859 | 154.834 |
| ('native15-real__lgbm__C2_physio_past', 120, 'aci', 'low')                 |      0.832 | 146.844 |
| ('native15-real__lgbm__C2_physio_past', 120, 'cqr', 'all')                 |      0.898 | 171.386 |
| ('native15-real__lgbm__C2_physio_past', 120, 'cqr', 'low')                 |      0.889 | 168.133 |
| ('native15-real__lgbm__C2_physio_past', 120, 'mondrian_cqr', 'all')        |      0.906 | 175.842 |
| ('native15-real__lgbm__C2_physio_past', 120, 'mondrian_cqr', 'low')        |      0.888 | 167.146 |
| ('native15-real__lgbm__C2_physio_past', 120, 'raw', 'all')                 |      0.835 | 145.481 |
| ('native15-real__lgbm__C2_physio_past', 120, 'raw', 'low')                 |      0.788 | 138.632 |
| ('native15-real__lgbm__C4_announced', 30, 'aci', 'all')                    |      0.876 |  54.888 |
| ('native15-real__lgbm__C4_announced', 30, 'aci', 'low')                    |      0.87  |  47.859 |
| ('native15-real__lgbm__C4_announced', 30, 'cqr', 'all')                    |      0.897 |  61.054 |
| ('native15-real__lgbm__C4_announced', 30, 'cqr', 'low')                    |      0.878 |  56.055 |
| ('native15-real__lgbm__C4_announced', 30, 'mondrian_cqr', 'all')           |      0.904 |  63.315 |
| ('native15-real__lgbm__C4_announced', 30, 'mondrian_cqr', 'low')           |      0.884 |  58.033 |
| ('native15-real__lgbm__C4_announced', 30, 'raw', 'all')                    |      0.857 |  51.383 |
| ('native15-real__lgbm__C4_announced', 30, 'raw', 'low')                    |      0.83  |  44.757 |
| ('native15-real__lgbm__C4_announced', 60, 'aci', 'all')                    |      0.865 |  97.237 |
| ('native15-real__lgbm__C4_announced', 60, 'aci', 'low')                    |      0.823 |  86.352 |
| ('native15-real__lgbm__C4_announced', 60, 'cqr', 'all')                    |      0.9   | 109.447 |
| ('native15-real__lgbm__C4_announced', 60, 'cqr', 'low')                    |      0.879 | 101.85  |
| ('native15-real__lgbm__C4_announced', 60, 'mondrian_cqr', 'all')           |      0.902 | 112.11  |
| ('native15-real__lgbm__C4_announced', 60, 'mondrian_cqr', 'low')           |      0.874 | 100.251 |
| ('native15-real__lgbm__C4_announced', 60, 'raw', 'all')                    |      0.839 |  90.745 |
| ('native15-real__lgbm__C4_announced', 60, 'raw', 'low')                    |      0.8   |  80.563 |
| ('native15-real__lgbm__C4_announced', 120, 'aci', 'all')                   |      0.847 | 145.365 |
| ('native15-real__lgbm__C4_announced', 120, 'aci', 'low')                   |      0.814 | 132.394 |
| ('native15-real__lgbm__C4_announced', 120, 'cqr', 'all')                   |      0.904 | 169.492 |
| ('native15-real__lgbm__C4_announced', 120, 'cqr', 'low')                   |      0.891 | 161.908 |
| ('native15-real__lgbm__C4_announced', 120, 'mondrian_cqr', 'all')          |      0.909 | 172.81  |
| ('native15-real__lgbm__C4_announced', 120, 'mondrian_cqr', 'low')          |      0.884 | 159.757 |
| ('native15-real__lgbm__C4_announced', 120, 'raw', 'all')                   |      0.807 | 134.468 |
| ('native15-real__lgbm__C4_announced', 120, 'raw', 'low')                   |      0.777 | 122.8   |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'aci', 'all')               |      0.847 |  55.351 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'aci', 'low')               |      0.879 |  59.227 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr', 'all')               |      0.909 |  67.69  |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'cqr', 'low')               |      0.949 |  73.191 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_cqr', 'all')      |      0.912 |  69.628 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'mondrian_cqr', 'low')      |      0.939 |  71.282 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'raw', 'all')               |      0.804 |  48.254 |
| ('native15-real__lgbm_local__C0_cgm_only', 30, 'raw', 'low')               |      0.825 |  52.815 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'aci', 'all')               |      0.831 |  95.993 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'aci', 'low')               |      0.856 |  99.407 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr', 'all')               |      0.908 | 119.336 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'cqr', 'low')               |      0.925 | 125.555 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_cqr', 'all')      |      0.906 | 122.112 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'mondrian_cqr', 'low')      |      0.914 | 121.692 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'raw', 'all')               |      0.77  |  83.225 |
| ('native15-real__lgbm_local__C0_cgm_only', 60, 'raw', 'low')               |      0.798 |  88.07  |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'aci', 'all')              |      0.804 | 139.121 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'aci', 'low')              |      0.784 | 141.049 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr', 'all')              |      0.906 | 178.59  |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'cqr', 'low')              |      0.912 | 183.85  |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_cqr', 'all')     |      0.895 | 182.617 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'mondrian_cqr', 'low')     |      0.884 | 177.496 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'raw', 'all')              |      0.718 | 118.464 |
| ('native15-real__lgbm_local__C0_cgm_only', 120, 'raw', 'low')              |      0.712 | 122.178 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'aci', 'all')            |      0.849 |  53.764 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'aci', 'low')            |      0.881 |  57.147 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'cqr', 'all')            |      0.904 |  63.944 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'cqr', 'low')            |      0.939 |  68.223 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'mondrian_cqr', 'all')   |      0.904 |  65.944 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'mondrian_cqr', 'low')   |      0.916 |  66.345 |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'raw', 'all')            |      0.79  |  46.9   |
| ('native15-real__lgbm_local__C2_physio_past', 30, 'raw', 'low')            |      0.833 |  50.328 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'aci', 'all')            |      0.84  |  94.844 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'aci', 'low')            |      0.893 |  96.331 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'cqr', 'all')            |      0.908 | 115.518 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'cqr', 'low')            |      0.926 | 119.191 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'mondrian_cqr', 'all')   |      0.91  | 117.116 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'mondrian_cqr', 'low')   |      0.913 | 115.448 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'raw', 'all')            |      0.783 |  81.476 |
| ('native15-real__lgbm_local__C2_physio_past', 60, 'raw', 'low')            |      0.813 |  84.002 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'aci', 'all')           |      0.81  | 137.406 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'aci', 'low')           |      0.797 | 139.392 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'cqr', 'all')           |      0.893 | 169.3   |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'cqr', 'low')           |      0.876 | 175.371 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'mondrian_cqr', 'all')  |      0.892 | 173.738 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'mondrian_cqr', 'low')  |      0.861 | 171.241 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'raw', 'all')           |      0.718 | 114.847 |
| ('native15-real__lgbm_local__C2_physio_past', 120, 'raw', 'low')           |      0.716 | 119.404 |
| ('native15-real__persistence__C0_cgm_only', 30, 'aci', 'all')              |      0.918 |  82.623 |
| ('native15-real__persistence__C0_cgm_only', 30, 'aci', 'low')              |      0.951 |  85.083 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr', 'all')              |      0.917 |  82.513 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr', 'low')              |      0.936 |  84.832 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'all')     |      0.92  |  83.4   |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'low')     |      0.921 |  79.667 |
| ('native15-real__persistence__C0_cgm_only', 30, 'raw', 'all')              |      0.922 |  84.006 |
| ('native15-real__persistence__C0_cgm_only', 30, 'raw', 'low')              |      0.949 |  86.46  |
| ('native15-real__persistence__C0_cgm_only', 60, 'aci', 'all')              |      0.914 | 138.376 |
| ('native15-real__persistence__C0_cgm_only', 60, 'aci', 'low')              |      0.888 | 142.131 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr', 'all')              |      0.915 | 137.327 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr', 'low')              |      0.897 | 141.008 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'all')     |      0.913 | 136.756 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'low')     |      0.895 | 135.582 |
| ('native15-real__persistence__C0_cgm_only', 60, 'raw', 'all')              |      0.917 | 139.474 |
| ('native15-real__persistence__C0_cgm_only', 60, 'raw', 'low')              |      0.897 | 143.017 |
| ('native15-real__persistence__C0_cgm_only', 120, 'aci', 'all')             |      0.915 | 208.377 |
| ('native15-real__persistence__C0_cgm_only', 120, 'aci', 'low')             |      0.855 | 213.473 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr', 'all')             |      0.912 | 207.29  |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr', 'low')             |      0.882 | 212.506 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'all')    |      0.913 | 206.896 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'low')    |      0.888 | 219.006 |
| ('native15-real__persistence__C0_cgm_only', 120, 'raw', 'all')             |      0.919 | 209.775 |
| ('native15-real__persistence__C0_cgm_only', 120, 'raw', 'low')             |      0.866 | 214.594 |

## Hypoglycemia onset risk
|   auroc |   auprc |   brier |   ece |   prevalence | run                                        |   window_min | recalibrated   |
|--------:|--------:|--------:|------:|-------------:|:-------------------------------------------|-------------:|:---------------|
|   0.849 |   0.182 |   0.044 | 0.007 |        0.052 | native15-real__arima__C0_cgm_only          |           60 | True           |
|   0.845 |   0.176 |   0.045 | 0.011 |        0.052 | native15-real__chronos2__C0_cgm_only       |           60 | True           |
|   0.862 |   0.184 |   0.044 | 0.007 |        0.052 | native15-real__chronos2_ctx7d__C0_cgm_only |           60 | True           |
|   0.857 |   0.186 |   0.044 | 0.004 |        0.052 | native15-real__lgbm__C0_cgm_only           |           60 | True           |
|   0.851 |   0.183 |   0.044 | 0.007 |        0.052 | native15-real__lgbm__C2_physio_past        |           60 | True           |
|   0.855 |   0.184 |   0.044 | 0.007 |        0.052 | native15-real__lgbm__C4_announced          |           60 | True           |
|   0.842 |   0.166 |   0.045 | 0.01  |        0.052 | native15-real__lgbm_local__C0_cgm_only     |           60 | True           |
|   0.842 |   0.168 |   0.045 | 0.008 |        0.052 | native15-real__lgbm_local__C2_physio_past  |           60 | True           |
|   0.822 |   0.155 |   0.045 | 0.003 |        0.052 | native15-real__persistence__C0_cgm_only    |           60 | True           |

## Alarms (event level)
| run                                        |   sensitivity |   false_alarms_per_day |   median_lead_min |
|:-------------------------------------------|--------------:|-----------------------:|------------------:|
| native15-real__arima__C0_cgm_only          |          0.97 |                   1.61 |             45    |
| native15-real__chronos2__C0_cgm_only       |          0.94 |                   2.03 |             46.25 |
| native15-real__chronos2_ctx7d__C0_cgm_only |          0.95 |                   1.72 |             44.69 |
| native15-real__lgbm__C0_cgm_only           |          0.98 |                   1.92 |             45.31 |
| native15-real__lgbm__C2_physio_past        |          0.98 |                   1.87 |             45.62 |
| native15-real__lgbm__C4_announced          |          0.98 |                   1.74 |             44.06 |
| native15-real__lgbm_local__C0_cgm_only     |          0.95 |                   1.7  |             44.38 |
| native15-real__lgbm_local__C2_physio_past  |          0.98 |                   2.06 |             44.69 |
| native15-real__persistence__C0_cgm_only    |          0.93 |                   1.46 |             43.75 |

## Error grids (% of points)
| run                                        |   horizon_min |   clarke_zA |   clarke_zB |   clarke_zC |   clarke_zD |   clarke_zE |   parkes_zA |   parkes_zB |   parkes_zC |   parkes_zD |   parkes_zE |
|:-------------------------------------------|--------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|
| native15-real__arima__C0_cgm_only          |            30 |        87.2 |        11.7 |         0.1 |         1   |         0   |        89.4 |        10.2 |         0.5 |         0   |           0 |
| native15-real__arima__C0_cgm_only          |            60 |        68.7 |        26.8 |         0.7 |         3.6 |         0.3 |        72.7 |        24   |         3.2 |         0.1 |           0 |
| native15-real__arima__C0_cgm_only          |           120 |        48.7 |        40.4 |         2.9 |         7   |         1.1 |        52.1 |        38.1 |         8.7 |         1.1 |           0 |
| native15-real__chronos2__C0_cgm_only       |            30 |        86.6 |        12.2 |         0   |         1.1 |         0   |        88.7 |        10.7 |         0.5 |         0   |           0 |
| native15-real__chronos2__C0_cgm_only       |            60 |        68.6 |        27.1 |         0.5 |         3.5 |         0.2 |        72.2 |        24.6 |         3   |         0.2 |           0 |
| native15-real__chronos2__C0_cgm_only       |           120 |        50.2 |        39.5 |         1.9 |         7.5 |         0.9 |        53.3 |        36.9 |         8.6 |         1.1 |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only |            30 |        87.3 |        11.4 |         0   |         1.3 |         0   |        89.5 |        10   |         0.5 |         0   |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only |            60 |        70.5 |        25.5 |         0.3 |         3.6 |         0.1 |        73.6 |        23.6 |         2.6 |         0.2 |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only |           120 |        52.1 |        37.6 |         1.4 |         8.3 |         0.7 |        54.9 |        36   |         8.1 |         1   |           0 |
| native15-real__lgbm__C0_cgm_only           |            30 |        87.6 |        10.7 |         0.1 |         1.6 |         0   |        89.4 |        10.1 |         0.5 |         0   |           0 |
| native15-real__lgbm__C0_cgm_only           |            60 |        68.3 |        25.1 |         0.4 |         6.2 |         0.1 |        71.5 |        25.2 |         3.2 |         0.1 |           0 |
| native15-real__lgbm__C0_cgm_only           |           120 |        46.5 |        40.1 |         1   |        12   |         0.5 |        48.2 |        39.5 |        11.5 |         0.9 |           0 |
| native15-real__lgbm__C2_physio_past        |            30 |        87.5 |        10.8 |         0.1 |         1.6 |         0   |        89.5 |         9.9 |         0.6 |         0   |           0 |
| native15-real__lgbm__C2_physio_past        |            60 |        68.3 |        24.7 |         0.3 |         6.5 |         0.1 |        71.4 |        24.4 |         4   |         0.1 |           0 |
| native15-real__lgbm__C2_physio_past        |           120 |        46.9 |        39.8 |         1   |        12   |         0.3 |        48.7 |        39.9 |        10.5 |         0.9 |           0 |
| native15-real__lgbm__C4_announced          |            30 |        87.7 |        10.7 |         0.1 |         1.5 |         0   |        89.6 |         9.8 |         0.5 |         0   |           0 |
| native15-real__lgbm__C4_announced          |            60 |        68.3 |        24.9 |         0.4 |         6.5 |         0.1 |        71.1 |        25.2 |         3.6 |         0.2 |           0 |
| native15-real__lgbm__C4_announced          |           120 |        45.8 |        41.1 |         0.9 |        11.9 |         0.3 |        47.8 |        40.9 |        10.3 |         0.9 |           0 |
| native15-real__lgbm_local__C0_cgm_only     |            30 |        85.6 |        12.3 |         0   |         2.1 |         0   |        88.1 |        11.3 |         0.6 |         0   |           0 |
| native15-real__lgbm_local__C0_cgm_only     |            60 |        64.8 |        28.4 |         0.3 |         6.4 |         0.1 |        68.1 |        27.3 |         4.5 |         0.1 |           0 |
| native15-real__lgbm_local__C0_cgm_only     |           120 |        45.1 |        41.5 |         1.3 |        11.3 |         0.7 |        46.3 |        39.9 |        11.6 |         2.2 |           0 |
| native15-real__lgbm_local__C2_physio_past  |            30 |        85.9 |        11.9 |         0   |         2.1 |         0   |        88.1 |        11.3 |         0.6 |         0   |           0 |
| native15-real__lgbm_local__C2_physio_past  |            60 |        65.8 |        27.3 |         0.3 |         6.5 |         0.1 |        68.5 |        27   |         4.3 |         0.2 |           0 |
| native15-real__lgbm_local__C2_physio_past  |           120 |        47.3 |        39.7 |         1.5 |        10.5 |         1   |        49.3 |        38.1 |        10.6 |         2   |           0 |
| native15-real__persistence__C0_cgm_only    |            30 |        82.1 |        16.2 |         0   |         1.7 |         0   |        83.9 |        15.5 |         0.6 |         0   |           0 |
| native15-real__persistence__C0_cgm_only    |            60 |        65.4 |        29.5 |         0.8 |         3.9 |         0.4 |        67.1 |        28.9 |         3.7 |         0.2 |           0 |
| native15-real__persistence__C0_cgm_only    |           120 |        46.7 |        41.9 |         3.1 |         6.7 |         1.6 |        50.5 |        38.7 |         9.3 |         1.5 |           0 |

## Runtime
| run                                        |   ms_per_forecast |
|:-------------------------------------------|------------------:|
| native15-real__arima__C0_cgm_only          |              4.25 |
| native15-real__chronos2__C0_cgm_only       |             17.47 |
| native15-real__chronos2_ctx7d__C0_cgm_only |             50.87 |
| native15-real__lgbm__C0_cgm_only           |              0.52 |
| native15-real__lgbm__C2_physio_past        |              1.27 |
| native15-real__lgbm__C4_announced          |              0.79 |
| native15-real__lgbm_local__C0_cgm_only     |              0.34 |
| native15-real__lgbm_local__C2_physio_past  |              0.35 |
| native15-real__persistence__C0_cgm_only    |              0    |
