# Results summary
scoring: real readings, alpha=0.1

## Accuracy (mean over patients)
|                                                              |   rmse |   mae |   mard |   wql |
|:-------------------------------------------------------------|-------:|------:|-------:|------:|
| ('native15-real__chronos2__C0_cgm_only', 30)                 |  19.52 | 13.73 |  10.13 |  7.17 |
| ('native15-real__chronos2__C0_cgm_only', 60)                 |  34.4  | 24.81 |  18.5  | 12.67 |
| ('native15-real__chronos2__C0_cgm_only', 120)                |  52.17 | 39.39 |  30.35 | 19.45 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30)           |  18.92 | 13.21 |   9.84 |  6.85 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60)           |  33.04 | 23.63 |  17.73 | 12    |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120)          |  48.85 | 36.89 |  28.68 | 17.84 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 30)  |  18.98 | 13.81 |  10.47 |  7.03 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 60)  |  32.33 | 23.63 |  18.15 | 11.92 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 120) |  47.42 | 36.4  |  28.94 | 17.54 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30)        |  19.68 | 14.1  |  10.51 |  7.31 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60)        |  33.2  | 24.38 |  18.44 | 12.39 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120)       |  49.15 | 37.92 |  29.61 | 18.44 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 30)      |  19.92 | 14.29 |  10.72 |  7.42 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 60)      |  33.42 | 24.5  |  18.67 | 12.48 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 120)     |  48.86 | 37.74 |  29.54 | 18.47 |
| ('native15-real__lgbm__C0_cgm_only', 30)                     |  19.25 | 13.52 |  10.09 |  7.14 |
| ('native15-real__lgbm__C0_cgm_only', 60)                     |  33.91 | 24.52 |  18.78 | 12.76 |
| ('native15-real__lgbm__C0_cgm_only', 120)                    |  51.91 | 40.19 |  31.59 | 19.83 |
| ('native15-real__persistence__C0_cgm_only', 30)              |  22.9  | 16.28 |  11.85 |  8.81 |
| ('native15-real__persistence__C0_cgm_only', 60)              |  38.44 | 27.95 |  20.59 | 14.79 |
| ('native15-real__persistence__C0_cgm_only', 120)             |  57.98 | 43.55 |  33.14 | 22.47 |
| ('native15-real__timesfm25__C0_cgm_only', 30)                |  18.71 | 13.12 |   9.74 |  6.95 |
| ('native15-real__timesfm25__C0_cgm_only', 60)                |  33.46 | 24.11 |  18.02 | 12.64 |
| ('native15-real__timesfm25__C0_cgm_only', 120)               |  50.43 | 38.25 |  29.52 | 19.28 |

## Accuracy by insulin delivery (CSII vs MDI)
|                                                              |   False |   True |
|:-------------------------------------------------------------|--------:|-------:|
| ('native15-real__chronos2__C0_cgm_only', 30)                 |   20.7  |  18.6  |
| ('native15-real__chronos2__C0_cgm_only', 60)                 |   36.63 |  32.64 |
| ('native15-real__chronos2__C0_cgm_only', 120)                |   53.58 |  51.06 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 30)           |   19.97 |  18.09 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 60)           |   35.02 |  31.49 |
| ('native15-real__chronos2_ctx7d__C0_cgm_only', 120)          |   49.64 |  48.23 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 30)  |   19.53 |  18.55 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 60)  |   33.9  |  31.11 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 120) |   48.33 |  46.71 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30)        |   20.67 |  18.9  |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60)        |   35.31 |  31.53 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120)       |   50.56 |  48.04 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 30)      |   20.56 |  19.43 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 60)      |   35.16 |  32.06 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 120)     |   49.56 |  48.3  |
| ('native15-real__lgbm__C0_cgm_only', 30)                     |   19.82 |  18.8  |
| ('native15-real__lgbm__C0_cgm_only', 60)                     |   35.37 |  32.77 |
| ('native15-real__lgbm__C0_cgm_only', 120)                    |   53.32 |  50.8  |
| ('native15-real__persistence__C0_cgm_only', 30)              |   24.07 |  21.98 |
| ('native15-real__persistence__C0_cgm_only', 60)              |   40.56 |  36.77 |
| ('native15-real__persistence__C0_cgm_only', 120)             |   60.03 |  56.36 |
| ('native15-real__timesfm25__C0_cgm_only', 30)                |   19.66 |  17.97 |
| ('native15-real__timesfm25__C0_cgm_only', 60)                |   35.67 |  31.73 |
| ('native15-real__timesfm25__C0_cgm_only', 120)               |   51.96 |  49.22 |

## 90% interval coverage / width
|                                                                                        |   coverage |   width |
|:---------------------------------------------------------------------------------------|-----------:|--------:|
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
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 30, 'aci', 'all')              |      0.883 |  60.734 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 30, 'aci', 'low')              |      0.842 |  55.197 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 30, 'cqr', 'all')              |      0.904 |  65.118 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 30, 'cqr', 'low')              |      0.881 |  57.596 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 30, 'cqr_pooled', 'all')       |      0.903 |  62.061 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 30, 'cqr_pooled', 'low')       |      0.874 |  56.182 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 30, 'mondrian_cqr', 'all')     |      0.901 |  64.857 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 30, 'mondrian_cqr', 'low')     |      0.881 |  57.757 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 30, 'mondrian_pooled', 'all')  |      0.899 |  61.498 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 30, 'mondrian_pooled', 'low')  |      0.93  |  61.993 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 30, 'raw', 'all')              |      0.875 |  58.494 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 30, 'raw', 'low')              |      0.829 |  52.615 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 60, 'aci', 'all')              |      0.875 |  99.721 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 60, 'aci', 'low')              |      0.837 |  90.084 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 60, 'cqr', 'all')              |      0.906 | 109.79  |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 60, 'cqr', 'low')              |      0.905 |  97.772 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 60, 'cqr_pooled', 'all')       |      0.901 | 104.564 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 60, 'cqr_pooled', 'low')       |      0.905 |  94.431 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 60, 'mondrian_cqr', 'all')     |      0.908 | 110.763 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 60, 'mondrian_cqr', 'low')     |      0.905 |  97.782 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 60, 'mondrian_pooled', 'all')  |      0.902 | 105.023 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 60, 'mondrian_pooled', 'low')  |      0.892 |  92.723 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 60, 'raw', 'all')              |      0.87  |  96.011 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 60, 'raw', 'low')              |      0.828 |  85.878 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 120, 'aci', 'all')             |      0.881 | 147.49  |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 120, 'aci', 'low')             |      0.868 | 138.715 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 120, 'cqr', 'all')             |      0.891 | 156.541 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 120, 'cqr', 'low')             |      0.884 | 146.029 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 120, 'cqr_pooled', 'all')      |      0.903 | 152.248 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 120, 'cqr_pooled', 'low')      |      0.898 | 142.88  |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 120, 'mondrian_cqr', 'all')    |      0.903 | 161.187 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 120, 'mondrian_cqr', 'low')    |      0.884 | 146.141 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 120, 'mondrian_pooled', 'all') |      0.903 | 153.879 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 120, 'mondrian_pooled', 'low') |      0.87  | 135.755 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 120, 'raw', 'all')             |      0.878 | 144.203 |
| ('native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only', 120, 'raw', 'low')             |      0.863 | 134.834 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'aci', 'all')                    |      0.892 |  63.289 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'aci', 'low')                    |      0.883 |  61.738 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'cqr', 'all')                    |      0.905 |  66.681 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'cqr', 'low')                    |      0.911 |  64.674 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'cqr_pooled', 'all')             |      0.905 |  65.289 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'cqr_pooled', 'low')             |      0.923 |  63.515 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'mondrian_cqr', 'all')           |      0.909 |  68.563 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'mondrian_cqr', 'low')           |      0.911 |  64.625 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'mondrian_pooled', 'all')        |      0.907 |  64.882 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'mondrian_pooled', 'low')        |      0.948 |  67.548 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'raw', 'all')                    |      0.889 |  61.758 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'raw', 'low')                    |      0.884 |  59.983 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'aci', 'all')                    |      0.885 | 103.515 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'aci', 'low')                    |      0.896 |  97.02  |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'cqr', 'all')                    |      0.905 | 111.186 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'cqr', 'low')                    |      0.889 | 103.826 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'cqr_pooled', 'all')             |      0.905 | 107.627 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'cqr_pooled', 'low')             |      0.928 | 101.328 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'mondrian_cqr', 'all')           |      0.91  | 113.896 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'mondrian_cqr', 'low')           |      0.889 | 103.826 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'mondrian_pooled', 'all')        |      0.907 | 107.931 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'mondrian_pooled', 'low')        |      0.913 |  99.408 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'raw', 'all')                    |      0.879 | 100.869 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'raw', 'low')                    |      0.889 |  94.571 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'aci', 'all')                   |      0.885 | 153.975 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'aci', 'low')                   |      0.894 | 147.514 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'cqr', 'all')                   |      0.895 | 162.593 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'cqr', 'low')                   |      0.889 | 153.918 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'cqr_pooled', 'all')            |      0.895 | 157.47  |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'cqr_pooled', 'low')            |      0.911 | 150.473 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'mondrian_cqr', 'all')          |      0.902 | 169.223 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'mondrian_cqr', 'low')          |      0.886 | 153.379 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'mondrian_pooled', 'all')       |      0.89  | 157.8   |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'mondrian_pooled', 'low')       |      0.857 | 141.611 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'raw', 'all')                   |      0.88  | 151.222 |
| ('native15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'raw', 'low')                   |      0.878 | 144.225 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 30, 'aci', 'all')                  |      0.897 |  63.812 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 30, 'aci', 'low')                  |      0.924 |  60.695 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 30, 'cqr', 'all')                  |      0.897 |  66.673 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 30, 'cqr', 'low')                  |      0.912 |  63.889 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 30, 'cqr_pooled', 'all')           |      0.899 |  64.29  |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 30, 'cqr_pooled', 'low')           |      0.929 |  61.378 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 30, 'mondrian_cqr', 'all')         |      0.901 |  68.797 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 30, 'mondrian_cqr', 'low')         |      0.91  |  63.603 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 30, 'mondrian_pooled', 'all')      |      0.904 |  64.973 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 30, 'mondrian_pooled', 'low')      |      0.932 |  62.112 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 30, 'raw', 'all')                  |      0.888 |  62.492 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 30, 'raw', 'low')                  |      0.904 |  59.581 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 60, 'aci', 'all')                  |      0.872 | 101.31  |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 60, 'aci', 'low')                  |      0.904 |  96.301 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 60, 'cqr', 'all')                  |      0.901 | 108.854 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 60, 'cqr', 'low')                  |      0.92  | 103.289 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 60, 'cqr_pooled', 'all')           |      0.892 | 103.142 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 60, 'cqr_pooled', 'low')           |      0.923 |  97.508 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 60, 'mondrian_cqr', 'all')         |      0.911 | 111.692 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 60, 'mondrian_cqr', 'low')         |      0.925 | 103.615 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 60, 'mondrian_pooled', 'all')      |      0.893 | 103.832 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 60, 'mondrian_pooled', 'low')      |      0.89  |  94.294 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 60, 'raw', 'all')                  |      0.859 |  97.015 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 60, 'raw', 'low')                  |      0.883 |  91.381 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 120, 'aci', 'all')                 |      0.867 | 145.486 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 120, 'aci', 'low')                 |      0.878 | 139.292 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 120, 'cqr', 'all')                 |      0.897 | 160.442 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 120, 'cqr', 'low')                 |      0.901 | 151.764 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 120, 'cqr_pooled', 'all')          |      0.892 | 152.664 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 120, 'cqr_pooled', 'low')          |      0.902 | 145.016 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 120, 'mondrian_cqr', 'all')        |      0.906 | 166.636 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 120, 'mondrian_cqr', 'low')        |      0.899 | 151.677 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 120, 'mondrian_pooled', 'all')     |      0.89  | 154.128 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 120, 'mondrian_pooled', 'low')     |      0.871 | 136.357 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 120, 'raw', 'all')                 |      0.857 | 139.844 |
| ('native15-real__chronos2_lpofull500__C0_cgm_only', 120, 'raw', 'low')                 |      0.856 | 132.196 |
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
|   0.853 |   0.187 |   0.045 | 0.005 |        0.053 | native15-real__chronos2__C0_cgm_only                |           60 | True           |
|   0.861 |   0.183 |   0.044 | 0.007 |        0.053 | native15-real__chronos2_ctx7d__C0_cgm_only          |           60 | True           |
|   0.86  |   0.186 |   0.045 | 0.006 |        0.053 | native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only |           60 | True           |
|   0.841 |   0.173 |   0.045 | 0.002 |        0.053 | native15-real__chronos2_ftlpo500__C0_cgm_only       |           60 | True           |
|   0.844 |   0.17  |   0.045 | 0.002 |        0.053 | native15-real__chronos2_lpofull500__C0_cgm_only     |           60 | True           |
|   0.859 |   0.192 |   0.044 | 0.002 |        0.053 | native15-real__lgbm__C0_cgm_only                    |           60 | True           |
|   0.826 |   0.165 |   0.046 | 0.005 |        0.053 | native15-real__persistence__C0_cgm_only             |           60 | True           |
|   0.864 |   0.186 |   0.045 | 0.005 |        0.053 | native15-real__timesfm25__C0_cgm_only               |           60 | True           |

## Alarms (event level)
| run                                                 |   sensitivity |   false_alarms_per_day |   median_lead_min |
|:----------------------------------------------------|--------------:|-----------------------:|------------------:|
| native15-real__chronos2__C0_cgm_only                |          0.8  |                   5.06 |             34.77 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |          0.79 |                   3.98 |             33.07 |
| native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only |          0.87 |                   5.72 |             34.57 |
| native15-real__chronos2_ftlpo500__C0_cgm_only       |          0.78 |                   5.2  |             33.93 |
| native15-real__chronos2_lpofull500__C0_cgm_only     |          0.85 |                   5.88 |             34.89 |
| native15-real__lgbm__C0_cgm_only                    |          0.85 |                   6.54 |             34.57 |
| native15-real__persistence__C0_cgm_only             |          0.77 |                   5.01 |             33.07 |
| native15-real__timesfm25__C0_cgm_only               |          0.79 |                   4.57 |             33.07 |

## Error grids (% of points)
| run                                                 |   horizon_min |   clarke_zA |   clarke_zB |   clarke_zC |   clarke_zD |   clarke_zE |   parkes_zA |   parkes_zB |   parkes_zC |   parkes_zD |   parkes_zE |
|:----------------------------------------------------|--------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|
| native15-real__chronos2__C0_cgm_only                |            30 |        86.5 |        12.6 |         0   |         1   |         0   |        88.9 |        10.5 |         0.6 |         0   |           0 |
| native15-real__chronos2__C0_cgm_only                |            60 |        68.6 |        26.6 |         0.4 |         4.1 |         0.3 |        72.6 |        24   |         3.2 |         0.2 |           0 |
| native15-real__chronos2__C0_cgm_only                |           120 |        50.7 |        39.3 |         1.8 |         7.3 |         0.9 |        54.3 |        36.3 |         8.3 |         1.1 |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |            30 |        87   |        11.8 |         0   |         1.2 |         0   |        89.4 |        10.1 |         0.5 |         0   |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |            60 |        70.6 |        24.8 |         0.3 |         4.1 |         0.2 |        73.6 |        23.4 |         2.7 |         0.2 |           0 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |           120 |        52.3 |        37.5 |         1.4 |         8.2 |         0.6 |        55   |        35.9 |         8.2 |         0.9 |           0 |
| native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only |            30 |        86.5 |        11.3 |         0   |         2.2 |         0   |        89.8 |         9.7 |         0.5 |         0   |           0 |
| native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only |            60 |        70.7 |        23.7 |         0.2 |         5.3 |         0.1 |        73.1 |        23.5 |         3.1 |         0.2 |           0 |
| native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only |           120 |        51.8 |        37.4 |         0.9 |         9.7 |         0.2 |        54.1 |        36.1 |         9.1 |         0.7 |           0 |
| native15-real__chronos2_ftlpo500__C0_cgm_only       |            30 |        86.9 |        11   |         0   |         2.1 |         0   |        88.6 |        10.9 |         0.5 |         0   |           0 |
| native15-real__chronos2_ftlpo500__C0_cgm_only       |            60 |        71   |        23.4 |         0.3 |         5.1 |         0.2 |        73.1 |        23.4 |         3.3 |         0.2 |           0 |
| native15-real__chronos2_ftlpo500__C0_cgm_only       |           120 |        50.5 |        38.6 |         1.1 |         9.4 |         0.4 |        52.3 |        37.4 |         9.1 |         1.1 |           0 |
| native15-real__chronos2_lpofull500__C0_cgm_only     |            30 |        86.5 |        11.5 |         0   |         1.9 |         0   |        88.7 |        10.8 |         0.5 |         0   |           0 |
| native15-real__chronos2_lpofull500__C0_cgm_only     |            60 |        70.1 |        23.9 |         0.2 |         5.6 |         0.2 |        72.6 |        23.7 |         3.6 |         0.1 |           0 |
| native15-real__chronos2_lpofull500__C0_cgm_only     |           120 |        48.8 |        39.9 |         1.1 |         9.9 |         0.3 |        50.8 |        38.7 |         9.7 |         0.7 |           0 |
| native15-real__lgbm__C0_cgm_only                    |            30 |        87.7 |        10.6 |         0.1 |         1.7 |         0   |        89.5 |        10   |         0.5 |         0   |           0 |
| native15-real__lgbm__C0_cgm_only                    |            60 |        69.1 |        23.9 |         0.3 |         6.5 |         0.1 |        72.5 |        23.9 |         3.4 |         0.2 |           0 |
| native15-real__lgbm__C0_cgm_only                    |           120 |        47   |        39.8 |         0.9 |        11.9 |         0.4 |        49   |        38.7 |        11.4 |         0.9 |           0 |
| native15-real__persistence__C0_cgm_only             |            30 |        82.2 |        16.3 |         0   |         1.5 |         0   |        84.2 |        15.1 |         0.7 |         0   |           0 |
| native15-real__persistence__C0_cgm_only             |            60 |        65.7 |        28.9 |         0.7 |         4.2 |         0.4 |        67.1 |        29.1 |         3.6 |         0.2 |           0 |
| native15-real__persistence__C0_cgm_only             |           120 |        48.2 |        40.7 |         3   |         6.5 |         1.6 |        51.1 |        37.9 |         9.5 |         1.5 |           0 |
| native15-real__timesfm25__C0_cgm_only               |            30 |        87.7 |        10.9 |         0   |         1.4 |         0   |        89.9 |         9.7 |         0.5 |         0   |           0 |
| native15-real__timesfm25__C0_cgm_only               |            60 |        69.9 |        25.1 |         0.3 |         4.3 |         0.3 |        73.4 |        23.4 |         3   |         0.2 |           0 |
| native15-real__timesfm25__C0_cgm_only               |           120 |        51.8 |        38.4 |         1.4 |         7.6 |         0.7 |        53.7 |        36.5 |         8.9 |         0.9 |           0 |

## Runtime
| run                                                 |   ms_per_forecast |
|:----------------------------------------------------|------------------:|
| native15-real__chronos2__C0_cgm_only                |             17.47 |
| native15-real__chronos2_ctx7d__C0_cgm_only          |             50.87 |
| native15-real__chronos2_ctx7d_ftlpo500__C0_cgm_only |             89.24 |
| native15-real__chronos2_ftlpo500__C0_cgm_only       |             31.89 |
| native15-real__chronos2_lpofull500__C0_cgm_only     |             25.73 |
| native15-real__lgbm__C0_cgm_only                    |              0.52 |
| native15-real__persistence__C0_cgm_only             |              0    |
| native15-real__timesfm25__C0_cgm_only               |             82.03 |
