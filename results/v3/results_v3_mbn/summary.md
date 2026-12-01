# Results summary
scoring: real readings, alpha=0.1

## Accuracy (mean over patients)
|                                                     |   rmse |   mae |   mard |   wql |
|:----------------------------------------------------|-------:|------:|-------:|------:|
| ('sub15-real__chronos2__C0_cgm_only', 30)           |  24.13 | 17.46 |  12.56 |  8.88 |
| ('sub15-real__chronos2__C0_cgm_only', 60)           |  38.44 | 28.64 |  20.79 | 14.28 |
| ('sub15-real__chronos2__C0_cgm_only', 120)          |  52.49 | 39.99 |  29.1  | 19.51 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 30)     |  23.43 | 17.11 |  12.38 |  8.62 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 60)     |  36.55 | 27.48 |  20.05 | 13.48 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 120)    |  48.45 | 36.77 |  26.86 | 17.88 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 30)     |  23.47 | 17.15 |  12.38 |  8.67 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 60)     |  35.95 | 27.11 |  19.76 | 13.33 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 120)    |  47.76 | 36.41 |  26.49 | 17.85 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 30)  |  23.44 | 17.23 |  12.4  |  8.71 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 60)  |  36.03 | 27.1  |  19.6  | 13.37 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 120) |  47.72 | 36.28 |  26.08 | 17.84 |
| ('sub15-real__lgbm__C0_cgm_only', 30)               |  22.99 | 16.61 |  12.03 |  8.49 |
| ('sub15-real__lgbm__C0_cgm_only', 60)               |  36.18 | 27.03 |  19.77 | 13.54 |
| ('sub15-real__lgbm__C0_cgm_only', 120)              |  49.08 | 37.36 |  27.03 | 18.42 |
| ('sub15-real__nhits__C0_cgm_only', 30)              |  23.61 | 17.27 |  12.48 |  8.81 |
| ('sub15-real__nhits__C0_cgm_only', 60)              |  36.95 | 27.85 |  20.3  | 13.77 |
| ('sub15-real__nhits__C0_cgm_only', 120)             |  48.75 | 37.57 |  27.17 | 18.34 |
| ('sub15-real__persistence__C0_cgm_only', 30)        |  26.8  | 19.43 |  13.8  | 10.34 |
| ('sub15-real__persistence__C0_cgm_only', 60)        |  41.92 | 31.32 |  22.52 | 16.26 |
| ('sub15-real__persistence__C0_cgm_only', 120)       |  58.85 | 45.03 |  32.61 | 22.92 |
| ('sub15-real__timesfm25__C0_cgm_only', 30)          |  23.15 | 16.75 |  12.06 |  8.72 |
| ('sub15-real__timesfm25__C0_cgm_only', 60)          |  36.88 | 27.59 |  20.01 | 14.06 |
| ('sub15-real__timesfm25__C0_cgm_only', 120)         |  49.74 | 37.88 |  27.39 | 19.06 |

## Accuracy by insulin delivery (CSII vs MDI)
|                                                     |   False |
|:----------------------------------------------------|--------:|
| ('sub15-real__chronos2__C0_cgm_only', 30)           |   24.13 |
| ('sub15-real__chronos2__C0_cgm_only', 60)           |   38.44 |
| ('sub15-real__chronos2__C0_cgm_only', 120)          |   52.49 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 30)     |   23.43 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 60)     |   36.55 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 120)    |   48.45 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 30)     |   23.47 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 60)     |   35.95 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 120)    |   47.76 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 30)  |   23.44 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 60)  |   36.03 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 120) |   47.72 |
| ('sub15-real__lgbm__C0_cgm_only', 30)               |   22.99 |
| ('sub15-real__lgbm__C0_cgm_only', 60)               |   36.18 |
| ('sub15-real__lgbm__C0_cgm_only', 120)              |   49.08 |
| ('sub15-real__nhits__C0_cgm_only', 30)              |   23.61 |
| ('sub15-real__nhits__C0_cgm_only', 60)              |   36.95 |
| ('sub15-real__nhits__C0_cgm_only', 120)             |   48.75 |
| ('sub15-real__persistence__C0_cgm_only', 30)        |   26.8  |
| ('sub15-real__persistence__C0_cgm_only', 60)        |   41.92 |
| ('sub15-real__persistence__C0_cgm_only', 120)       |   58.85 |
| ('sub15-real__timesfm25__C0_cgm_only', 30)          |   23.15 |
| ('sub15-real__timesfm25__C0_cgm_only', 60)          |   36.88 |
| ('sub15-real__timesfm25__C0_cgm_only', 120)         |   49.74 |

## 90% interval coverage / width
|                                                                               |   coverage |   width |
|:------------------------------------------------------------------------------|-----------:|--------:|
| ('sub15-real__chronos2__C0_cgm_only', 30, 'aci', 'all')                       |      0.879 |  70.546 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'aci', 'low')                       |      0.833 |  60.006 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'cqr', 'all')                       |      0.913 |  78.844 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'cqr', 'low')                       |      0.861 |  65.92  |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'cqr_pooled', 'all')                |      0.902 |  74.748 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'cqr_pooled', 'low')                |      0.856 |  63.671 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'all')              |      0.912 |  80.67  |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'low')              |      0.862 |  66.231 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'mondrian_pooled', 'all')           |      0.9   |  74.56  |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'mondrian_pooled', 'low')           |      0.889 |  74.278 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'raw', 'all')                       |      0.869 |  67.637 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'raw', 'low')                       |      0.818 |  56.56  |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'aci', 'all')                       |      0.885 | 113.128 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'aci', 'low')                       |      0.807 |  93.828 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'cqr', 'all')                       |      0.915 | 130.189 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'cqr', 'low')                       |      0.85  | 111.449 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'cqr_pooled', 'all')                |      0.913 | 123.598 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'cqr_pooled', 'low')                |      0.844 | 104.37  |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'all')              |      0.917 | 131.565 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'low')              |      0.85  | 111.654 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'mondrian_pooled', 'all')           |      0.915 | 124.598 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'mondrian_pooled', 'low')           |      0.895 | 128.172 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'raw', 'all')                       |      0.876 | 110.237 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'raw', 'low')                       |      0.789 |  91.009 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'aci', 'all')                      |      0.891 | 162.23  |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'aci', 'low')                      |      0.846 | 144.359 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'cqr', 'all')                      |      0.904 | 172.863 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'cqr', 'low')                      |      0.859 | 156.103 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'cqr_pooled', 'all')               |      0.9   | 164.762 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'cqr_pooled', 'low')               |      0.852 | 146.541 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'all')             |      0.902 | 174.87  |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'low')             |      0.86  | 156.943 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'mondrian_pooled', 'all')          |      0.899 | 163.837 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'mondrian_pooled', 'low')          |      0.873 | 155.471 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'raw', 'all')                      |      0.887 | 159.105 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'raw', 'low')                      |      0.842 | 140.884 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 30, 'aci', 'all')                 |      0.889 |  70.89  |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 30, 'aci', 'low')                 |      0.837 |  58.089 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr', 'all')                 |      0.905 |  76.514 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr', 'low')                 |      0.851 |  61.504 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr_pooled', 'all')          |      0.9   |  72.807 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 30, 'cqr_pooled', 'low')          |      0.856 |  59.661 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_cqr', 'all')        |      0.91  |  78.446 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_cqr', 'low')        |      0.852 |  61.721 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_pooled', 'all')     |      0.896 |  72.332 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 30, 'mondrian_pooled', 'low')     |      0.888 |  66.698 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 30, 'raw', 'all')                 |      0.881 |  69.124 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 30, 'raw', 'low')                 |      0.824 |  55.978 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 60, 'aci', 'all')                 |      0.894 | 110.406 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 60, 'aci', 'low')                 |      0.844 |  90.725 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr', 'all')                 |      0.921 | 124.313 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr', 'low')                 |      0.88  | 104.146 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr_pooled', 'all')          |      0.911 | 116.754 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 60, 'cqr_pooled', 'low')          |      0.864 |  96.951 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_cqr', 'all')        |      0.922 | 124.688 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_cqr', 'low')        |      0.88  | 104.268 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_pooled', 'all')     |      0.913 | 117.466 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 60, 'mondrian_pooled', 'low')     |      0.891 | 109.781 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 60, 'raw', 'all')                 |      0.889 | 108.636 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 60, 'raw', 'low')                 |      0.84  |  88.833 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 120, 'aci', 'all')                |      0.897 | 149.542 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 120, 'aci', 'low')                |      0.885 | 135.131 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr', 'all')                |      0.908 | 158.879 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr', 'low')                |      0.901 | 144.433 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr_pooled', 'all')         |      0.903 | 151.49  |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 120, 'cqr_pooled', 'low')         |      0.893 | 136.028 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_cqr', 'all')       |      0.911 | 160.652 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_cqr', 'low')       |      0.901 | 144.954 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_pooled', 'all')    |      0.902 | 151.28  |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 120, 'mondrian_pooled', 'low')    |      0.893 | 136.96  |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 120, 'raw', 'all')                |      0.894 | 147.716 |
| ('sub15-real__chronos2_ctx7d__C0_cgm_only', 120, 'raw', 'low')                |      0.878 | 132.255 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 30, 'aci', 'all')                 |      0.893 |  73.077 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 30, 'aci', 'low')                 |      0.902 |  72.341 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 30, 'cqr', 'all')                 |      0.91  |  79.135 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 30, 'cqr', 'low')                 |      0.921 |  75.863 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 30, 'cqr_pooled', 'all')          |      0.902 |  74.865 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 30, 'cqr_pooled', 'low')          |      0.919 |  74.069 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 30, 'mondrian_cqr', 'all')        |      0.911 |  80.207 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 30, 'mondrian_cqr', 'low')        |      0.921 |  75.891 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 30, 'mondrian_pooled', 'all')     |      0.902 |  75.035 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 30, 'mondrian_pooled', 'low')     |      0.906 |  71.529 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 30, 'raw', 'all')                 |      0.889 |  71.365 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 30, 'raw', 'low')                 |      0.9   |  70.569 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 60, 'aci', 'all')                 |      0.901 | 114.245 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 60, 'aci', 'low')                 |      0.909 | 108.557 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 60, 'cqr', 'all')                 |      0.924 | 125.987 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 60, 'cqr', 'low')                 |      0.919 | 119.938 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 60, 'cqr_pooled', 'all')          |      0.918 | 120.158 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 60, 'cqr_pooled', 'low')          |      0.915 | 114.388 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 60, 'mondrian_cqr', 'all')        |      0.92  | 125.722 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 60, 'mondrian_cqr', 'low')        |      0.919 | 120.18  |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 60, 'mondrian_pooled', 'all')     |      0.917 | 119.968 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 60, 'mondrian_pooled', 'low')     |      0.914 | 110.092 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 60, 'raw', 'all')                 |      0.898 | 112.765 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 60, 'raw', 'low')                 |      0.903 | 106.995 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 120, 'aci', 'all')                |      0.901 | 156.961 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 120, 'aci', 'low')                |      0.913 | 149.81  |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 120, 'cqr', 'all')                |      0.917 | 167.326 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 120, 'cqr', 'low')                |      0.923 | 158.671 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 120, 'cqr_pooled', 'all')         |      0.905 | 157.415 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 120, 'cqr_pooled', 'low')         |      0.917 | 148.016 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 120, 'mondrian_cqr', 'all')       |      0.919 | 169.608 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 120, 'mondrian_cqr', 'low')       |      0.924 | 158.977 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 120, 'mondrian_pooled', 'all')    |      0.908 | 158.54  |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 120, 'mondrian_pooled', 'low')    |      0.915 | 146.71  |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 120, 'raw', 'all')                |      0.897 | 154.655 |
| ('sub15-real__chronos2_ft500__C0_cgm_only', 120, 'raw', 'low')                |      0.912 | 145.256 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'aci', 'all')              |      0.904 |  77.892 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'aci', 'low')              |      0.903 |  75.606 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'cqr', 'all')              |      0.904 |  78.81  |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'cqr', 'low')              |      0.898 |  75.17  |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'cqr_pooled', 'all')       |      0.897 |  75.269 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'cqr_pooled', 'low')       |      0.899 |  72.798 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'mondrian_cqr', 'all')     |      0.911 |  81.507 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'mondrian_cqr', 'low')     |      0.898 |  75.19  |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'mondrian_pooled', 'all')  |      0.897 |  75.115 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'mondrian_pooled', 'low')  |      0.899 |  72.798 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'raw', 'all')              |      0.902 |  76.824 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 30, 'raw', 'low')              |      0.901 |  74.353 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'aci', 'all')              |      0.906 | 117.194 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'aci', 'low')              |      0.889 | 111.263 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'cqr', 'all')              |      0.921 | 126.475 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'cqr', 'low')              |      0.914 | 121.205 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'cqr_pooled', 'all')       |      0.915 | 120.227 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'cqr_pooled', 'low')       |      0.9   | 114.183 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'mondrian_cqr', 'all')     |      0.92  | 127.922 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'mondrian_cqr', 'low')     |      0.914 | 121.482 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'mondrian_pooled', 'all')  |      0.917 | 121.211 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'mondrian_pooled', 'low')  |      0.894 | 111.409 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'raw', 'all')              |      0.906 | 116.21  |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 60, 'raw', 'low')              |      0.89  | 110.166 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'aci', 'all')             |      0.9   | 155.943 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'aci', 'low')             |      0.913 | 151.636 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'cqr', 'all')             |      0.915 | 167.777 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'cqr', 'low')             |      0.912 | 164.394 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'cqr_pooled', 'all')      |      0.906 | 157.244 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'cqr_pooled', 'low')      |      0.911 | 151.405 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'mondrian_cqr', 'all')    |      0.916 | 169.941 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'mondrian_cqr', 'low')    |      0.913 | 164.794 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'mondrian_pooled', 'all') |      0.907 | 157.894 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'mondrian_pooled', 'low') |      0.909 | 149.515 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'raw', 'all')             |      0.899 | 153.694 |
| ('sub15-real__chronos2_ftlpo500__C0_cgm_only', 120, 'raw', 'low')             |      0.908 | 147.854 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'aci', 'all')                           |      0.884 |  69.345 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'aci', 'low')                           |      0.865 |  65.641 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'cqr', 'all')                           |      0.907 |  77.074 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'cqr', 'low')                           |      0.869 |  70.662 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'cqr_pooled', 'all')                    |      0.896 |  71.729 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'cqr_pooled', 'low')                    |      0.887 |  67.918 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'all')                  |      0.91  |  79.106 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'low')                  |      0.869 |  70.662 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'mondrian_pooled', 'all')               |      0.898 |  72.069 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'mondrian_pooled', 'low')               |      0.887 |  68.205 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'raw', 'all')                           |      0.878 |  67.858 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'raw', 'low')                           |      0.862 |  64.048 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'aci', 'all')                           |      0.893 | 113.683 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'aci', 'low')                           |      0.865 | 106.176 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'cqr', 'all')                           |      0.922 | 128.548 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'cqr', 'low')                           |      0.913 | 120.842 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'cqr_pooled', 'all')                    |      0.914 | 121.417 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'cqr_pooled', 'low')                    |      0.899 | 113.976 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'all')                  |      0.927 | 131.514 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'low')                  |      0.913 | 120.844 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'mondrian_pooled', 'all')               |      0.914 | 121.577 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'mondrian_pooled', 'low')               |      0.902 | 117.848 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'raw', 'all')                           |      0.891 | 112.442 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'raw', 'low')                           |      0.865 | 105     |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'aci', 'all')                          |      0.885 | 153.33  |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'aci', 'low')                          |      0.872 | 147.637 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'cqr', 'all')                          |      0.917 | 170.463 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'cqr', 'low')                          |      0.912 | 164.11  |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'cqr_pooled', 'all')                   |      0.912 | 162.662 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'cqr_pooled', 'low')                   |      0.905 | 155.467 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'all')                 |      0.921 | 174.289 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'low')                 |      0.912 | 164.11  |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'mondrian_pooled', 'all')              |      0.911 | 162.508 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'mondrian_pooled', 'low')              |      0.908 | 156.366 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'raw', 'all')                          |      0.881 | 151.381 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'raw', 'low')                          |      0.865 | 144.186 |
| ('sub15-real__nhits__C0_cgm_only', 30, 'aci', 'all')                          |      0.887 |  72.833 |
| ('sub15-real__nhits__C0_cgm_only', 30, 'aci', 'low')                          |      0.902 |  73.874 |
| ('sub15-real__nhits__C0_cgm_only', 30, 'cqr', 'all')                          |      0.9   |  78.488 |
| ('sub15-real__nhits__C0_cgm_only', 30, 'cqr', 'low')                          |      0.905 |  77.32  |
| ('sub15-real__nhits__C0_cgm_only', 30, 'cqr_pooled', 'all')                   |      0.892 |  73.511 |
| ('sub15-real__nhits__C0_cgm_only', 30, 'cqr_pooled', 'low')                   |      0.914 |  74.915 |
| ('sub15-real__nhits__C0_cgm_only', 30, 'mondrian_cqr', 'all')                 |      0.903 |  80.57  |
| ('sub15-real__nhits__C0_cgm_only', 30, 'mondrian_cqr', 'low')                 |      0.905 |  77.158 |
| ('sub15-real__nhits__C0_cgm_only', 30, 'mondrian_pooled', 'all')              |      0.895 |  74.66  |
| ('sub15-real__nhits__C0_cgm_only', 30, 'mondrian_pooled', 'low')              |      0.869 |  67.783 |
| ('sub15-real__nhits__C0_cgm_only', 30, 'raw', 'all')                          |      0.88  |  71.053 |
| ('sub15-real__nhits__C0_cgm_only', 30, 'raw', 'low')                          |      0.898 |  72.458 |
| ('sub15-real__nhits__C0_cgm_only', 60, 'aci', 'all')                          |      0.89  | 114.423 |
| ('sub15-real__nhits__C0_cgm_only', 60, 'aci', 'low')                          |      0.92  | 115.293 |
| ('sub15-real__nhits__C0_cgm_only', 60, 'cqr', 'all')                          |      0.914 | 126.919 |
| ('sub15-real__nhits__C0_cgm_only', 60, 'cqr', 'low')                          |      0.921 | 126.87  |
| ('sub15-real__nhits__C0_cgm_only', 60, 'cqr_pooled', 'all')                   |      0.905 | 119.979 |
| ('sub15-real__nhits__C0_cgm_only', 60, 'cqr_pooled', 'low')                   |      0.931 | 121.347 |
| ('sub15-real__nhits__C0_cgm_only', 60, 'mondrian_cqr', 'all')                 |      0.917 | 129.868 |
| ('sub15-real__nhits__C0_cgm_only', 60, 'mondrian_cqr', 'low')                 |      0.921 | 126.87  |
| ('sub15-real__nhits__C0_cgm_only', 60, 'mondrian_pooled', 'all')              |      0.907 | 120.853 |
| ('sub15-real__nhits__C0_cgm_only', 60, 'mondrian_pooled', 'low')              |      0.931 | 119.642 |
| ('sub15-real__nhits__C0_cgm_only', 60, 'raw', 'all')                          |      0.883 | 112.499 |
| ('sub15-real__nhits__C0_cgm_only', 60, 'raw', 'low')                          |      0.91  | 113.867 |
| ('sub15-real__nhits__C0_cgm_only', 120, 'aci', 'all')                         |      0.881 | 153.378 |
| ('sub15-real__nhits__C0_cgm_only', 120, 'aci', 'low')                         |      0.923 | 155.181 |
| ('sub15-real__nhits__C0_cgm_only', 120, 'cqr', 'all')                         |      0.909 | 166.011 |
| ('sub15-real__nhits__C0_cgm_only', 120, 'cqr', 'low')                         |      0.927 | 165.955 |
| ('sub15-real__nhits__C0_cgm_only', 120, 'cqr_pooled', 'all')                  |      0.899 | 158.558 |
| ('sub15-real__nhits__C0_cgm_only', 120, 'cqr_pooled', 'low')                  |      0.935 | 159.425 |
| ('sub15-real__nhits__C0_cgm_only', 120, 'mondrian_cqr', 'all')                |      0.914 | 169.104 |
| ('sub15-real__nhits__C0_cgm_only', 120, 'mondrian_cqr', 'low')                |      0.927 | 166.149 |
| ('sub15-real__nhits__C0_cgm_only', 120, 'mondrian_pooled', 'all')             |      0.901 | 159.046 |
| ('sub15-real__nhits__C0_cgm_only', 120, 'mondrian_pooled', 'low')             |      0.91  | 146.851 |
| ('sub15-real__nhits__C0_cgm_only', 120, 'raw', 'all')                         |      0.876 | 150.383 |
| ('sub15-real__nhits__C0_cgm_only', 120, 'raw', 'low')                         |      0.923 | 151.25  |
| ('sub15-real__persistence__C0_cgm_only', 30, 'aci', 'all')                    |      0.904 |  90.964 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'aci', 'low')                    |      0.909 |  89.297 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'cqr', 'all')                    |      0.916 |  99.777 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'cqr', 'low')                    |      0.918 |  95.467 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'cqr_pooled', 'all')             |      0.914 |  94.371 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'cqr_pooled', 'low')             |      0.911 |  91.972 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'all')           |      0.906 |  95.952 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'low')           |      0.917 |  94.93  |
| ('sub15-real__persistence__C0_cgm_only', 30, 'mondrian_pooled', 'all')        |      0.91  |  92.956 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'mondrian_pooled', 'low')        |      0.912 |  95.172 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'raw', 'all')                    |      0.903 |  90.371 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'raw', 'low')                    |      0.91  |  87.972 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'aci', 'all')                    |      0.905 | 145.475 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'aci', 'low')                    |      0.871 | 142.317 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'cqr', 'all')                    |      0.911 | 155.646 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'cqr', 'low')                    |      0.868 | 151.993 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'cqr_pooled', 'all')             |      0.914 | 150.758 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'cqr_pooled', 'low')             |      0.873 | 146.841 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'all')           |      0.9   | 145.633 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'low')           |      0.869 | 152.334 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'mondrian_pooled', 'all')        |      0.912 | 150.664 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'mondrian_pooled', 'low')        |      0.921 | 176.841 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'raw', 'all')                    |      0.901 | 144.758 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'raw', 'low')                    |      0.867 | 140.841 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'aci', 'all')                   |      0.905 | 202.408 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'aci', 'low')                   |      0.827 | 197.044 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'cqr', 'all')                   |      0.911 | 214.322 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'cqr', 'low')                   |      0.88  | 217.116 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'cqr_pooled', 'all')            |      0.906 | 203.794 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'cqr_pooled', 'low')            |      0.845 | 196.798 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'all')          |      0.898 | 198.273 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'low')          |      0.88  | 217.604 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'mondrian_pooled', 'all')       |      0.912 | 205.945 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'mondrian_pooled', 'low')       |      0.892 | 236.798 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'raw', 'all')                   |      0.904 | 201.794 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'raw', 'low')                   |      0.839 | 194.798 |
| ('sub15-real__timesfm25__C0_cgm_only', 30, 'aci', 'all')                      |      0.855 |  62.798 |
| ('sub15-real__timesfm25__C0_cgm_only', 30, 'aci', 'low')                      |      0.83  |  53.393 |
| ('sub15-real__timesfm25__C0_cgm_only', 30, 'cqr', 'all')                      |      0.911 |  77.996 |
| ('sub15-real__timesfm25__C0_cgm_only', 30, 'cqr', 'low')                      |      0.868 |  66.266 |
| ('sub15-real__timesfm25__C0_cgm_only', 30, 'cqr_pooled', 'all')               |      0.905 |  72.907 |
| ('sub15-real__timesfm25__C0_cgm_only', 30, 'cqr_pooled', 'low')               |      0.876 |  63.562 |
| ('sub15-real__timesfm25__C0_cgm_only', 30, 'mondrian_cqr', 'all')             |      0.912 |  79.508 |
| ('sub15-real__timesfm25__C0_cgm_only', 30, 'mondrian_cqr', 'low')             |      0.868 |  66.522 |
| ('sub15-real__timesfm25__C0_cgm_only', 30, 'mondrian_pooled', 'all')          |      0.903 |  73.756 |
| ('sub15-real__timesfm25__C0_cgm_only', 30, 'mondrian_pooled', 'low')          |      0.92  |  74.805 |
| ('sub15-real__timesfm25__C0_cgm_only', 30, 'raw', 'all')                      |      0.852 |  62.243 |
| ('sub15-real__timesfm25__C0_cgm_only', 30, 'raw', 'low')                      |      0.826 |  52.898 |
| ('sub15-real__timesfm25__C0_cgm_only', 60, 'aci', 'all')                      |      0.84  |  95.348 |
| ('sub15-real__timesfm25__C0_cgm_only', 60, 'aci', 'low')                      |      0.797 |  83.933 |
| ('sub15-real__timesfm25__C0_cgm_only', 60, 'cqr', 'all')                      |      0.921 | 129.902 |
| ('sub15-real__timesfm25__C0_cgm_only', 60, 'cqr', 'low')                      |      0.876 | 117.407 |
| ('sub15-real__timesfm25__C0_cgm_only', 60, 'cqr_pooled', 'all')               |      0.919 | 122.832 |
| ('sub15-real__timesfm25__C0_cgm_only', 60, 'cqr_pooled', 'low')               |      0.868 | 111.541 |
| ('sub15-real__timesfm25__C0_cgm_only', 60, 'mondrian_cqr', 'all')             |      0.922 | 130.195 |
| ('sub15-real__timesfm25__C0_cgm_only', 60, 'mondrian_cqr', 'low')             |      0.876 | 117.637 |
| ('sub15-real__timesfm25__C0_cgm_only', 60, 'mondrian_pooled', 'all')          |      0.92  | 123.323 |
| ('sub15-real__timesfm25__C0_cgm_only', 60, 'mondrian_pooled', 'low')          |      0.887 | 123.048 |
| ('sub15-real__timesfm25__C0_cgm_only', 60, 'raw', 'all')                      |      0.836 |  94.321 |
| ('sub15-real__timesfm25__C0_cgm_only', 60, 'raw', 'low')                      |      0.796 |  83.031 |
| ('sub15-real__timesfm25__C0_cgm_only', 120, 'aci', 'all')                     |      0.836 | 132.554 |
| ('sub15-real__timesfm25__C0_cgm_only', 120, 'aci', 'low')                     |      0.803 | 120.061 |
| ('sub15-real__timesfm25__C0_cgm_only', 120, 'cqr', 'all')                     |      0.91  | 167.621 |
| ('sub15-real__timesfm25__C0_cgm_only', 120, 'cqr', 'low')                     |      0.863 | 155.696 |
| ('sub15-real__timesfm25__C0_cgm_only', 120, 'cqr_pooled', 'all')              |      0.901 | 157.772 |
| ('sub15-real__timesfm25__C0_cgm_only', 120, 'cqr_pooled', 'low')              |      0.862 | 145.215 |
| ('sub15-real__timesfm25__C0_cgm_only', 120, 'mondrian_cqr', 'all')            |      0.908 | 169.281 |
| ('sub15-real__timesfm25__C0_cgm_only', 120, 'mondrian_cqr', 'low')            |      0.865 | 156.438 |
| ('sub15-real__timesfm25__C0_cgm_only', 120, 'mondrian_pooled', 'all')         |      0.906 | 159.855 |
| ('sub15-real__timesfm25__C0_cgm_only', 120, 'mondrian_pooled', 'low')         |      0.884 | 159.5   |
| ('sub15-real__timesfm25__C0_cgm_only', 120, 'raw', 'all')                     |      0.833 | 130.882 |
| ('sub15-real__timesfm25__C0_cgm_only', 120, 'raw', 'low')                     |      0.8   | 118.324 |

## Hypoglycemia onset risk
|   auroc |   auprc |   brier |   ece |   prevalence | run                                        |   window_min | recalibrated   |
|--------:|--------:|--------:|------:|-------------:|:-------------------------------------------|-------------:|:---------------|
|   0.86  |   0.183 |   0.038 | 0.002 |        0.045 | sub15-real__chronos2__C0_cgm_only          |           60 | True           |
|   0.861 |   0.182 |   0.038 | 0.002 |        0.045 | sub15-real__chronos2_ctx7d__C0_cgm_only    |           60 | True           |
|   0.856 |   0.176 |   0.038 | 0.002 |        0.045 | sub15-real__chronos2_ft500__C0_cgm_only    |           60 | True           |
|   0.851 |   0.175 |   0.038 | 0.003 |        0.045 | sub15-real__chronos2_ftlpo500__C0_cgm_only |           60 | True           |
|   0.851 |   0.18  |   0.038 | 0.004 |        0.045 | sub15-real__lgbm__C0_cgm_only              |           60 | True           |
|   0.845 |   0.175 |   0.039 | 0.004 |        0.045 | sub15-real__nhits__C0_cgm_only             |           60 | True           |
|   0.812 |   0.155 |   0.039 | 0.002 |        0.045 | sub15-real__persistence__C0_cgm_only       |           60 | True           |
|   0.861 |   0.182 |   0.038 | 0.003 |        0.045 | sub15-real__timesfm25__C0_cgm_only         |           60 | True           |

## Alarms (event level)
| run                                        |   sensitivity |   false_alarms_per_day |   median_lead_min |
|:-------------------------------------------|--------------:|-----------------------:|------------------:|
| sub15-real__chronos2__C0_cgm_only          |          0.84 |                   5.43 |             33.97 |
| sub15-real__chronos2_ctx7d__C0_cgm_only    |          0.84 |                   5.4  |             34.12 |
| sub15-real__chronos2_ft500__C0_cgm_only    |          0.88 |                   7.65 |             34.74 |
| sub15-real__chronos2_ftlpo500__C0_cgm_only |          0.75 |                   4.94 |             32.5  |
| sub15-real__lgbm__C0_cgm_only              |          0.85 |                   6.17 |             34.2  |
| sub15-real__nhits__C0_cgm_only             |          0.82 |                   5.8  |             32.79 |
| sub15-real__persistence__C0_cgm_only       |          0.92 |                  10.9  |             34.56 |
| sub15-real__timesfm25__C0_cgm_only         |          0.83 |                   5.63 |             33.75 |

## Error grids (% of points)
| run                                        |   horizon_min |   clarke_zA |   clarke_zB |   clarke_zC |   clarke_zD |   clarke_zE |   parkes_zA |   parkes_zB |   parkes_zC |   parkes_zD |   parkes_zE |
|:-------------------------------------------|--------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|
| sub15-real__chronos2__C0_cgm_only          |            30 |        81.8 |        16.6 |         0.2 |         1.4 |         0   |        84.3 |        14.8 |         0.9 |         0   |           0 |
| sub15-real__chronos2__C0_cgm_only          |            60 |        62.5 |        33.1 |         0.8 |         3.3 |         0.2 |        66.2 |        30.1 |         3.4 |         0.3 |           0 |
| sub15-real__chronos2__C0_cgm_only          |           120 |        48.1 |        43.8 |         1.8 |         5.7 |         0.5 |        50.9 |        40.7 |         7.7 |         0.8 |           0 |
| sub15-real__chronos2_ctx7d__C0_cgm_only    |            30 |        82.7 |        15.6 |         0.1 |         1.7 |         0   |        84.9 |        14.1 |         1   |         0   |           0 |
| sub15-real__chronos2_ctx7d__C0_cgm_only    |            60 |        64.3 |        31.5 |         0.3 |         3.8 |         0.1 |        67.8 |        28.7 |         3.3 |         0.2 |           0 |
| sub15-real__chronos2_ctx7d__C0_cgm_only    |           120 |        51.7 |        41   |         0.6 |         6.4 |         0.3 |        53.6 |        39.2 |         6.6 |         0.6 |           0 |
| sub15-real__chronos2_ft500__C0_cgm_only    |            30 |        82.1 |        15.7 |         0.1 |         2.1 |         0   |        84.5 |        14.6 |         0.8 |         0   |           0 |
| sub15-real__chronos2_ft500__C0_cgm_only    |            60 |        64.1 |        31.4 |         0.4 |         4   |         0.1 |        67.5 |        29.2 |         3.1 |         0.3 |           0 |
| sub15-real__chronos2_ft500__C0_cgm_only    |           120 |        51.6 |        41   |         0.6 |         6.6 |         0.2 |        53.3 |        39.9 |         6.4 |         0.5 |           0 |
| sub15-real__chronos2_ftlpo500__C0_cgm_only |            30 |        82.1 |        15.8 |         0   |         2.1 |         0   |        84.5 |        14.7 |         0.8 |         0   |           0 |
| sub15-real__chronos2_ftlpo500__C0_cgm_only |            60 |        64.9 |        30.8 |         0.2 |         4   |         0   |        67.7 |        29   |         3.1 |         0.2 |           0 |
| sub15-real__chronos2_ftlpo500__C0_cgm_only |           120 |        52.1 |        40.6 |         0.3 |         6.8 |         0.2 |        53.5 |        39.9 |         6.1 |         0.5 |           0 |
| sub15-real__lgbm__C0_cgm_only              |            30 |        82.7 |        15.1 |         0.1 |         2.1 |         0   |        85.5 |        13.6 |         0.9 |         0   |           0 |
| sub15-real__lgbm__C0_cgm_only              |            60 |        64.2 |        31.3 |         0.3 |         4.2 |         0.1 |        66.9 |        29.5 |         3.3 |         0.3 |           0 |
| sub15-real__lgbm__C0_cgm_only              |           120 |        49.6 |        42.5 |         0.2 |         7.5 |         0.2 |        51   |        41.4 |         7   |         0.7 |           0 |
| sub15-real__nhits__C0_cgm_only             |            30 |        81.8 |        16.2 |         0.1 |         2   |         0   |        84   |        15   |         0.9 |         0   |           0 |
| sub15-real__nhits__C0_cgm_only             |            60 |        63   |        32.6 |         0.4 |         3.9 |         0.1 |        66.1 |        30   |         3.6 |         0.3 |           0 |
| sub15-real__nhits__C0_cgm_only             |           120 |        50.5 |        41.8 |         0.5 |         6.9 |         0.3 |        51.1 |        42   |         6.2 |         0.6 |           0 |
| sub15-real__persistence__C0_cgm_only       |            30 |        78.5 |        19.7 |         0.2 |         1.5 |         0   |        80.8 |        17.9 |         1.3 |         0   |           0 |
| sub15-real__persistence__C0_cgm_only       |            60 |        59.2 |        35.9 |         1.1 |         3.3 |         0.5 |        63.2 |        32.7 |         3.8 |         0.4 |           0 |
| sub15-real__persistence__C0_cgm_only       |           120 |        44.4 |        46.3 |         3.2 |         4.9 |         1.2 |        46.9 |        43.2 |         8.8 |         1.1 |           0 |
| sub15-real__timesfm25__C0_cgm_only         |            30 |        83.2 |        15.2 |         0   |         1.5 |         0   |        85.1 |        14.1 |         0.8 |         0   |           0 |
| sub15-real__timesfm25__C0_cgm_only         |            60 |        64.1 |        31.9 |         0.4 |         3.5 |         0.1 |        66.8 |        29.8 |         3.2 |         0.3 |           0 |
| sub15-real__timesfm25__C0_cgm_only         |           120 |        49.5 |        43.1 |         0.8 |         6.3 |         0.3 |        52   |        40.8 |         6.6 |         0.7 |           0 |

## Runtime
| run                                        |   ms_per_forecast |
|:-------------------------------------------|------------------:|
| sub15-real__chronos2__C0_cgm_only          |             18.99 |
| sub15-real__chronos2_ctx7d__C0_cgm_only    |             52.47 |
| sub15-real__chronos2_ft500__C0_cgm_only    |             28.67 |
| sub15-real__chronos2_ftlpo500__C0_cgm_only |             32.77 |
| sub15-real__lgbm__C0_cgm_only              |              0.7  |
| sub15-real__nhits__C0_cgm_only             |              0.04 |
| sub15-real__persistence__C0_cgm_only       |              0    |
| sub15-real__timesfm25__C0_cgm_only         |             53.02 |
