# Results summary
scoring: real readings, alpha=0.1

## Accuracy (mean over patients)
|                                                  |   rmse |   mae |   mard |   wql |
|:-------------------------------------------------|-------:|------:|-------:|------:|
| ('native15-real__chronos2__C0_cgm_only', 30)     |  20.17 | 14.14 |  10.07 |  7.34 |
| ('native15-real__chronos2__C0_cgm_only', 60)     |  35.46 | 25.56 |  18.37 | 13.04 |
| ('native15-real__chronos2__C0_cgm_only', 120)    |  53.77 | 40.5  |  30.05 | 20    |
| ('native15-real__lgbm__C0_cgm_only', 30)         |  19.89 | 13.94 |   9.9  |  7.37 |
| ('native15-real__lgbm__C0_cgm_only', 60)         |  35.01 | 25.51 |  18.18 | 13.35 |
| ('native15-real__lgbm__C0_cgm_only', 120)        |  53.46 | 41.02 |  29.68 | 20.51 |
| ('native15-real__persistence__C0_cgm_only', 30)  |  23.58 | 16.93 |  11.92 |  9.05 |
| ('native15-real__persistence__C0_cgm_only', 60)  |  39.55 | 29.04 |  20.64 | 15.26 |
| ('native15-real__persistence__C0_cgm_only', 120) |  59.34 | 45    |  32.79 | 23.05 |
| ('native15-real__timesfm25__C0_cgm_only', 30)    |  19.42 | 13.53 |   9.68 |  7.15 |
| ('native15-real__timesfm25__C0_cgm_only', 60)    |  34.54 | 24.85 |  17.95 | 12.98 |
| ('native15-real__timesfm25__C0_cgm_only', 120)   |  52.06 | 39.27 |  29.32 | 19.89 |

## Accuracy by insulin delivery (CSII vs MDI)
|                                                  |   False |   True |
|:-------------------------------------------------|--------:|-------:|
| ('native15-real__chronos2__C0_cgm_only', 30)     |   21.05 |  19.47 |
| ('native15-real__chronos2__C0_cgm_only', 60)     |   37.04 |  34.23 |
| ('native15-real__chronos2__C0_cgm_only', 120)    |   54.67 |  53.06 |
| ('native15-real__lgbm__C0_cgm_only', 30)         |   20.63 |  19.32 |
| ('native15-real__lgbm__C0_cgm_only', 60)         |   36.38 |  33.94 |
| ('native15-real__lgbm__C0_cgm_only', 120)        |   54.3  |  52.8  |
| ('native15-real__persistence__C0_cgm_only', 30)  |   24.57 |  22.8  |
| ('native15-real__persistence__C0_cgm_only', 60)  |   41.1  |  38.33 |
| ('native15-real__persistence__C0_cgm_only', 120) |   60.46 |  58.47 |
| ('native15-real__timesfm25__C0_cgm_only', 30)    |   20.26 |  18.76 |
| ('native15-real__timesfm25__C0_cgm_only', 60)    |   36.01 |  33.39 |
| ('native15-real__timesfm25__C0_cgm_only', 120)   |   52.92 |  51.38 |

## 90% interval coverage / width
|                                                                            |   coverage |   width |
|:---------------------------------------------------------------------------|-----------:|--------:|
| ('native15-real__chronos2__C0_cgm_only', 30, 'aci', 'all')                 |      0.895 |  62.502 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'aci', 'low')                 |      0.876 |  59.38  |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr', 'all')                 |      0.904 |  65.637 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr', 'low')                 |      0.869 |  61.283 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr_pooled', 'all')          |      0.901 |  61.946 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'cqr_pooled', 'low')          |      0.863 |  57.202 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'all')        |      0.904 |  66.186 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'low')        |      0.872 |  61.759 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_pooled', 'all')     |      0.907 |  62.864 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'mondrian_pooled', 'low')     |      0.887 |  60.712 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'raw', 'all')                 |      0.879 |  57.651 |
| ('native15-real__chronos2__C0_cgm_only', 30, 'raw', 'low')                 |      0.841 |  52.907 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'aci', 'all')                 |      0.892 | 108.619 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'aci', 'low')                 |      0.84  |  98.803 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr', 'all')                 |      0.906 | 117.395 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr', 'low')                 |      0.856 | 107.678 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr_pooled', 'all')          |      0.899 | 108.64  |
| ('native15-real__chronos2__C0_cgm_only', 60, 'cqr_pooled', 'low')          |      0.847 |  98.142 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'all')        |      0.901 | 116.941 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'low')        |      0.856 | 107.306 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_pooled', 'all')     |      0.901 | 109.29  |
| ('native15-real__chronos2__C0_cgm_only', 60, 'mondrian_pooled', 'low')     |      0.854 | 100.914 |
| ('native15-real__chronos2__C0_cgm_only', 60, 'raw', 'all')                 |      0.874 | 100.34  |
| ('native15-real__chronos2__C0_cgm_only', 60, 'raw', 'low')                 |      0.819 |  89.842 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'aci', 'all')                |      0.891 | 169.416 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'aci', 'low')                |      0.859 | 162.867 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr', 'all')                |      0.904 | 178.062 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr', 'low')                |      0.869 | 171.805 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr_pooled', 'all')         |      0.895 | 167.03  |
| ('native15-real__chronos2__C0_cgm_only', 120, 'cqr_pooled', 'low')         |      0.859 | 160.262 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'all')       |      0.902 | 183.44  |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'low')       |      0.865 | 170.883 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_pooled', 'all')    |      0.887 | 165.549 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'mondrian_pooled', 'low')    |      0.804 | 142.479 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'raw', 'all')                |      0.876 | 158.718 |
| ('native15-real__chronos2__C0_cgm_only', 120, 'raw', 'low')                |      0.841 | 151.95  |
| ('native15-real__lgbm__C0_cgm_only', 30, 'aci', 'all')                     |      0.883 |  58.245 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'aci', 'low')                     |      0.848 |  52.308 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr', 'all')                     |      0.929 |  70.999 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr', 'low')                     |      0.912 |  66.505 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr_pooled', 'all')              |      0.926 |  69.331 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr_pooled', 'low')              |      0.912 |  63.412 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'all')            |      0.927 |  72.643 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'low')            |      0.907 |  65.712 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_pooled', 'all')         |      0.924 |  69.307 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_pooled', 'low')         |      0.889 |  58.654 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'raw', 'all')                     |      0.85  |  52.196 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'raw', 'low')                     |      0.805 |  46.276 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'aci', 'all')                     |      0.871 | 104.899 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'aci', 'low')                     |      0.829 |  96.965 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr', 'all')                     |      0.917 | 126.452 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr', 'low')                     |      0.896 | 123.105 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr_pooled', 'all')              |      0.909 | 115.905 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr_pooled', 'low')              |      0.891 | 109.943 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'all')            |      0.917 | 129.014 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'low')            |      0.896 | 122.797 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_pooled', 'all')         |      0.912 | 118.609 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_pooled', 'low')         |      0.868 |  99.931 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'raw', 'all')                     |      0.828 |  93.015 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'raw', 'low')                     |      0.783 |  87.054 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'aci', 'all')                    |      0.858 | 154.786 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'aci', 'low')                    |      0.844 | 146.999 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr', 'all')                    |      0.923 | 188.872 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr', 'low')                    |      0.904 | 185.833 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr_pooled', 'all')             |      0.913 | 178.162 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr_pooled', 'low')             |      0.907 | 173.209 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'all')           |      0.919 | 191.66  |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'low')           |      0.903 | 185.657 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_pooled', 'all')        |      0.918 | 181.403 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_pooled', 'low')        |      0.87  | 155.648 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'raw', 'all')                    |      0.808 | 136.865 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'raw', 'low')                    |      0.782 | 131.913 |
| ('native15-real__persistence__C0_cgm_only', 30, 'aci', 'all')              |      0.914 |  84.784 |
| ('native15-real__persistence__C0_cgm_only', 30, 'aci', 'low')              |      0.929 |  86.983 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr', 'all')              |      0.927 |  90.206 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr', 'low')              |      0.935 |  93.295 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr_pooled', 'all')       |      0.921 |  87.705 |
| ('native15-real__persistence__C0_cgm_only', 30, 'cqr_pooled', 'low')       |      0.93  |  89.843 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'all')     |      0.925 |  90.035 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'low')     |      0.936 |  92.553 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_pooled', 'all')  |      0.919 |  87.115 |
| ('native15-real__persistence__C0_cgm_only', 30, 'mondrian_pooled', 'low')  |      0.921 |  81.843 |
| ('native15-real__persistence__C0_cgm_only', 30, 'raw', 'all')              |      0.921 |  87.705 |
| ('native15-real__persistence__C0_cgm_only', 30, 'raw', 'low')              |      0.93  |  89.843 |
| ('native15-real__persistence__C0_cgm_only', 60, 'aci', 'all')              |      0.911 | 140.047 |
| ('native15-real__persistence__C0_cgm_only', 60, 'aci', 'low')              |      0.881 | 142.702 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr', 'all')              |      0.918 | 147.294 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr', 'low')              |      0.893 | 152.069 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr_pooled', 'all')       |      0.919 | 144.791 |
| ('native15-real__persistence__C0_cgm_only', 60, 'cqr_pooled', 'low')       |      0.888 | 147.745 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'all')     |      0.912 | 147.156 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'low')     |      0.891 | 149.9   |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_pooled', 'all')  |      0.918 | 143.077 |
| ('native15-real__persistence__C0_cgm_only', 60, 'mondrian_pooled', 'low')  |      0.863 | 131.745 |
| ('native15-real__persistence__C0_cgm_only', 60, 'raw', 'all')              |      0.916 | 142.791 |
| ('native15-real__persistence__C0_cgm_only', 60, 'raw', 'low')              |      0.884 | 145.745 |
| ('native15-real__persistence__C0_cgm_only', 120, 'aci', 'all')             |      0.908 | 211.373 |
| ('native15-real__persistence__C0_cgm_only', 120, 'aci', 'low')             |      0.856 | 214.096 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr', 'all')             |      0.924 | 228.416 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr', 'low')             |      0.874 | 234.545 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr_pooled', 'all')      |      0.921 | 224.671 |
| ('native15-real__persistence__C0_cgm_only', 120, 'cqr_pooled', 'low')      |      0.874 | 228.891 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'all')    |      0.911 | 221.753 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'low')    |      0.872 | 232.212 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_pooled', 'all') |      0.923 | 225.489 |
| ('native15-real__persistence__C0_cgm_only', 120, 'mondrian_pooled', 'low') |      0.861 | 223.091 |
| ('native15-real__persistence__C0_cgm_only', 120, 'raw', 'all')             |      0.906 | 212.571 |
| ('native15-real__persistence__C0_cgm_only', 120, 'raw', 'low')             |      0.855 | 216.791 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'aci', 'all')                |      0.881 |  55.858 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'aci', 'low')                |      0.871 |  52.915 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr', 'all')                |      0.913 |  65.599 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr', 'low')                |      0.896 |  63.143 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr_pooled', 'all')         |      0.905 |  60.371 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'cqr_pooled', 'low')         |      0.892 |  57.356 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_cqr', 'all')       |      0.907 |  65.204 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_cqr', 'low')       |      0.894 |  63.15  |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_pooled', 'all')    |      0.905 |  60.506 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'mondrian_pooled', 'low')    |      0.892 |  56.517 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'raw', 'all')                |      0.876 |  54.613 |
| ('native15-real__timesfm25__C0_cgm_only', 30, 'raw', 'low')                |      0.861 |  51.598 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'aci', 'all')                |      0.859 |  93.33  |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'aci', 'low')                |      0.828 |  90.572 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr', 'all')                |      0.914 | 117.981 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr', 'low')                |      0.884 | 116.299 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr_pooled', 'all')         |      0.908 | 111.61  |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'cqr_pooled', 'low')         |      0.876 | 108.738 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_cqr', 'all')       |      0.915 | 118.457 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_cqr', 'low')       |      0.881 | 115.15  |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_pooled', 'all')    |      0.908 | 111.208 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'mondrian_pooled', 'low')    |      0.858 | 100.287 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'raw', 'all')                |      0.849 |  89.769 |
| ('native15-real__timesfm25__C0_cgm_only', 60, 'raw', 'low')                |      0.82  |  86.897 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'aci', 'all')               |      0.845 | 141.725 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'aci', 'low')               |      0.807 | 139.054 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr', 'all')               |      0.907 | 176.035 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr', 'low')               |      0.869 | 175.138 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr_pooled', 'all')        |      0.902 | 165.841 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'cqr_pooled', 'low')        |      0.856 | 163.182 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_cqr', 'all')      |      0.903 | 179.172 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_cqr', 'low')      |      0.867 | 174.24  |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_pooled', 'all')   |      0.904 | 168.048 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'mondrian_pooled', 'low')   |      0.846 | 157.28  |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'raw', 'all')               |      0.83  | 134.836 |
| ('native15-real__timesfm25__C0_cgm_only', 120, 'raw', 'low')               |      0.795 | 132.176 |

## Hypoglycemia onset risk
|   auroc |   auprc |   brier |   ece |   prevalence | run                                     |   window_min | recalibrated   |
|--------:|--------:|--------:|------:|-------------:|:----------------------------------------|-------------:|:---------------|
|   0.864 |   0.181 |   0.041 | 0.01  |        0.048 | native15-real__chronos2__C0_cgm_only    |           60 | True           |
|   0.871 |   0.18  |   0.041 | 0.007 |        0.048 | native15-real__lgbm__C0_cgm_only        |           60 | True           |
|   0.833 |   0.148 |   0.042 | 0.003 |        0.048 | native15-real__persistence__C0_cgm_only |           60 | True           |
|   0.87  |   0.184 |   0.041 | 0.008 |        0.048 | native15-real__timesfm25__C0_cgm_only   |           60 | True           |

## Alarms (event level)
| run                                     |   sensitivity |   false_alarms_per_day |   median_lead_min |
|:----------------------------------------|--------------:|-----------------------:|------------------:|
| native15-real__chronos2__C0_cgm_only    |          0.93 |                   1.76 |             42.81 |
| native15-real__lgbm__C0_cgm_only        |          0.96 |                   1.89 |             44.69 |
| native15-real__persistence__C0_cgm_only |          0.97 |                   1.55 |             46.56 |
| native15-real__timesfm25__C0_cgm_only   |          0.98 |                   1.8  |             42.19 |

## Error grids (% of points)
| run                                     |   horizon_min |   clarke_zA |   clarke_zB |   clarke_zC |   clarke_zD |   clarke_zE |   parkes_zA |   parkes_zB |   parkes_zC |   parkes_zD |   parkes_zE |
|:----------------------------------------|--------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|
| native15-real__chronos2__C0_cgm_only    |            30 |        86.5 |        12.3 |         0   |         1.1 |         0   |        88.5 |        11.1 |         0.3 |         0   |           0 |
| native15-real__chronos2__C0_cgm_only    |            60 |        68.7 |        27.1 |         0.4 |         3.6 |         0.2 |        72.1 |        25   |         2.8 |         0.1 |           0 |
| native15-real__chronos2__C0_cgm_only    |           120 |        50.3 |        39.6 |         1.9 |         7.2 |         0.9 |        53.1 |        37.4 |         8.5 |         1   |           0 |
| native15-real__lgbm__C0_cgm_only        |            30 |        87.2 |        11.1 |         0   |         1.7 |         0   |        89.3 |        10.3 |         0.3 |         0   |           0 |
| native15-real__lgbm__C0_cgm_only        |            60 |        68.3 |        25.7 |         0.2 |         5.6 |         0.1 |        71.4 |        25.7 |         2.8 |         0.1 |           0 |
| native15-real__lgbm__C0_cgm_only        |           120 |        48   |        39.9 |         0.8 |        10.9 |         0.4 |        48.9 |        40.6 |         9.6 |         0.8 |           0 |
| native15-real__persistence__C0_cgm_only |            30 |        82.2 |        16   |         0   |         1.7 |         0   |        84.4 |        15.1 |         0.5 |         0   |           0 |
| native15-real__persistence__C0_cgm_only |            60 |        63.9 |        31.1 |         0.8 |         3.9 |         0.4 |        66.6 |        29.7 |         3.5 |         0.2 |           0 |
| native15-real__persistence__C0_cgm_only |           120 |        46.8 |        42   |         2.9 |         6.8 |         1.5 |        49.9 |        39.5 |         9.3 |         1.3 |           0 |
| native15-real__timesfm25__C0_cgm_only   |            30 |        86.9 |        11.6 |         0   |         1.5 |         0   |        89.6 |        10.1 |         0.3 |         0   |           0 |
| native15-real__timesfm25__C0_cgm_only   |            60 |        69   |        26.4 |         0.3 |         4.1 |         0.2 |        72.1 |        25.1 |         2.7 |         0.1 |           0 |
| native15-real__timesfm25__C0_cgm_only   |           120 |        51.1 |        38.9 |         1.4 |         8   |         0.7 |        53.4 |        37.3 |         8.4 |         0.9 |           0 |

## Runtime
| run                                     |   ms_per_forecast |
|:----------------------------------------|------------------:|
| native15-real__chronos2__C0_cgm_only    |             18.3  |
| native15-real__lgbm__C0_cgm_only        |              0.37 |
| native15-real__persistence__C0_cgm_only |              0    |
| native15-real__timesfm25__C0_cgm_only   |             35.65 |
