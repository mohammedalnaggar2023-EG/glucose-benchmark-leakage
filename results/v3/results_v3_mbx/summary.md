# Results summary
scoring: real readings, alpha=0.1

## Accuracy (mean over patients)
|                                               |   rmse |   mae |   mard |   wql |
|:----------------------------------------------|-------:|------:|-------:|------:|
| ('sub15-real__chronos2__C0_cgm_only', 30)     |  23.13 | 16.81 |  12.33 |  8.61 |
| ('sub15-real__chronos2__C0_cgm_only', 60)     |  37.02 | 27.73 |  20.3  | 13.87 |
| ('sub15-real__chronos2__C0_cgm_only', 120)    |  50.54 | 38.57 |  28.26 | 18.96 |
| ('sub15-real__lgbm__C0_cgm_only', 30)         |  21.97 | 15.95 |  11.82 |  8.15 |
| ('sub15-real__lgbm__C0_cgm_only', 60)         |  35.37 | 26.29 |  19.33 | 13.24 |
| ('sub15-real__lgbm__C0_cgm_only', 120)        |  47.88 | 36.49 |  26.59 | 18    |
| ('sub15-real__persistence__C0_cgm_only', 30)  |  25.54 | 18.68 |  13.58 |  9.8  |
| ('sub15-real__persistence__C0_cgm_only', 60)  |  40.28 | 30.05 |  21.78 | 15.55 |
| ('sub15-real__persistence__C0_cgm_only', 120) |  56.4  | 43    |  31.33 | 21.87 |

## Accuracy by insulin delivery (CSII vs MDI)
|                                               |   False |
|:----------------------------------------------|--------:|
| ('sub15-real__chronos2__C0_cgm_only', 30)     |   23.13 |
| ('sub15-real__chronos2__C0_cgm_only', 60)     |   37.02 |
| ('sub15-real__chronos2__C0_cgm_only', 120)    |   50.54 |
| ('sub15-real__lgbm__C0_cgm_only', 30)         |   21.97 |
| ('sub15-real__lgbm__C0_cgm_only', 60)         |   35.37 |
| ('sub15-real__lgbm__C0_cgm_only', 120)        |   47.88 |
| ('sub15-real__persistence__C0_cgm_only', 30)  |   25.54 |
| ('sub15-real__persistence__C0_cgm_only', 60)  |   40.28 |
| ('sub15-real__persistence__C0_cgm_only', 120) |   56.4  |

## 90% interval coverage / width
|                                                                         |   coverage |   width |
|:------------------------------------------------------------------------|-----------:|--------:|
| ('sub15-real__chronos2__C0_cgm_only', 30, 'aci', 'all')                 |      0.884 |  68.4   |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'aci', 'low')                 |      0.854 |  54.62  |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'cqr', 'all')                 |      0.923 |  84.236 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'cqr', 'low')                 |      0.903 |  69.067 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'cqr_pooled', 'all')          |      0.908 |  74.093 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'cqr_pooled', 'low')          |      0.877 |  60.175 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'all')        |      0.921 |  83.825 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'mondrian_cqr', 'low')        |      0.903 |  69.067 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'mondrian_pooled', 'all')     |      0.906 |  73.619 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'mondrian_pooled', 'low')     |      0.91  |  66.771 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'raw', 'all')                 |      0.878 |  66.929 |
| ('sub15-real__chronos2__C0_cgm_only', 30, 'raw', 'low')                 |      0.837 |  53.011 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'aci', 'all')                 |      0.882 | 110.467 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'aci', 'low')                 |      0.855 |  86.546 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'cqr', 'all')                 |      0.922 | 136.363 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'cqr', 'low')                 |      0.894 | 112.166 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'cqr_pooled', 'all')          |      0.901 | 117.133 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'cqr_pooled', 'low')          |      0.878 |  93.485 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'all')        |      0.922 | 136.07  |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'mondrian_cqr', 'low')        |      0.894 | 112.166 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'mondrian_pooled', 'all')     |      0.902 | 117.067 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'mondrian_pooled', 'low')     |      0.918 | 108.625 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'raw', 'all')                 |      0.878 | 108.282 |
| ('sub15-real__chronos2__C0_cgm_only', 60, 'raw', 'low')                 |      0.848 |  84.634 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'aci', 'all')                |      0.894 | 157.824 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'aci', 'low')                |      0.881 | 128.924 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'cqr', 'all')                |      0.921 | 179.829 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'cqr', 'low')                |      0.91  | 151.452 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'cqr_pooled', 'all')         |      0.901 | 161.102 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'cqr_pooled', 'low')         |      0.888 | 132.524 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'all')       |      0.921 | 179.622 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'mondrian_cqr', 'low')       |      0.91  | 151.452 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'mondrian_pooled', 'all')    |      0.903 | 161.94  |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'mondrian_pooled', 'low')    |      0.915 | 149.852 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'raw', 'all')                |      0.891 | 155.826 |
| ('sub15-real__chronos2__C0_cgm_only', 120, 'raw', 'low')                |      0.88  | 127.247 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'aci', 'all')                     |      0.892 |  67.577 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'aci', 'low')                     |      0.871 |  62.599 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'cqr', 'all')                     |      0.918 |  80.229 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'cqr', 'low')                     |      0.915 |  73.57  |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'cqr_pooled', 'all')              |      0.908 |  71.099 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'cqr_pooled', 'low')              |      0.899 |  66.192 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'all')            |      0.917 |  80.068 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'low')            |      0.915 |  73.57  |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'mondrian_pooled', 'all')         |      0.908 |  71.093 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'mondrian_pooled', 'low')         |      0.905 |  66.869 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'raw', 'all')                     |      0.89  |  66.958 |
| ('sub15-real__lgbm__C0_cgm_only', 30, 'raw', 'low')                     |      0.869 |  62.051 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'aci', 'all')                     |      0.897 | 112.496 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'aci', 'low')                     |      0.912 | 102.851 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'cqr', 'all')                     |      0.916 | 128.42  |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'cqr', 'low')                     |      0.927 | 117.349 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'cqr_pooled', 'all')              |      0.9   | 114.048 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'cqr_pooled', 'low')              |      0.919 | 104.328 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'all')            |      0.916 | 128.286 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'low')            |      0.927 | 117.349 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'mondrian_pooled', 'all')         |      0.901 | 114.488 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'mondrian_pooled', 'low')         |      0.907 | 101.864 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'raw', 'all')                     |      0.894 | 111.689 |
| ('sub15-real__lgbm__C0_cgm_only', 60, 'raw', 'low')                     |      0.907 | 101.969 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'aci', 'all')                    |      0.895 | 154.389 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'aci', 'low')                    |      0.909 | 138.523 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'cqr', 'all')                    |      0.919 | 172.752 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'cqr', 'low')                    |      0.938 | 160.55  |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'cqr_pooled', 'all')             |      0.905 | 157.634 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'cqr_pooled', 'low')             |      0.917 | 141.051 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'all')           |      0.918 | 172.608 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'low')           |      0.938 | 160.55  |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'mondrian_pooled', 'all')        |      0.904 | 157.641 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'mondrian_pooled', 'low')        |      0.905 | 138.821 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'raw', 'all')                    |      0.891 | 153.396 |
| ('sub15-real__lgbm__C0_cgm_only', 120, 'raw', 'low')                    |      0.897 | 136.813 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'aci', 'all')              |      0.904 |  85.509 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'aci', 'low')              |      0.903 |  79.36  |
| ('sub15-real__persistence__C0_cgm_only', 30, 'cqr', 'all')              |      0.916 |  96.445 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'cqr', 'low')              |      0.913 |  91.081 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'cqr_pooled', 'all')       |      0.912 |  87.054 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'cqr_pooled', 'low')       |      0.91  |  80.77  |
| ('sub15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'all')     |      0.915 |  96.174 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'mondrian_cqr', 'low')     |      0.913 |  91.081 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'mondrian_pooled', 'all')  |      0.906 |  87.061 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'mondrian_pooled', 'low')  |      0.898 |  77.77  |
| ('sub15-real__persistence__C0_cgm_only', 30, 'raw', 'all')              |      0.907 |  85.054 |
| ('sub15-real__persistence__C0_cgm_only', 30, 'raw', 'low')              |      0.905 |  78.77  |
| ('sub15-real__persistence__C0_cgm_only', 60, 'aci', 'all')              |      0.903 | 137.908 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'aci', 'low')              |      0.915 | 127.07  |
| ('sub15-real__persistence__C0_cgm_only', 60, 'cqr', 'all')              |      0.917 | 155.321 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'cqr', 'low')              |      0.928 | 144.792 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'cqr_pooled', 'all')       |      0.899 | 135.129 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'cqr_pooled', 'low')       |      0.914 | 124.568 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'all')     |      0.915 | 154.583 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'mondrian_cqr', 'low')     |      0.928 | 144.792 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'mondrian_pooled', 'all')  |      0.904 | 137.839 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'mondrian_pooled', 'low')  |      0.927 | 136.568 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'raw', 'all')              |      0.903 | 137.129 |
| ('sub15-real__persistence__C0_cgm_only', 60, 'raw', 'low')              |      0.917 | 126.568 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'aci', 'all')             |      0.898 | 193.633 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'aci', 'low')             |      0.883 | 176.158 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'cqr', 'all')             |      0.908 | 207.973 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'cqr', 'low')             |      0.901 | 195.726 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'cqr_pooled', 'all')      |      0.894 | 190.538 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'cqr_pooled', 'low')      |      0.877 | 173.62  |
| ('sub15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'all')    |      0.905 | 206.434 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'mondrian_cqr', 'low')    |      0.901 | 195.726 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'mondrian_pooled', 'all') |      0.893 | 187.881 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'mondrian_pooled', 'low') |      0.907 | 194.42  |
| ('sub15-real__persistence__C0_cgm_only', 120, 'raw', 'all')             |      0.897 | 192.538 |
| ('sub15-real__persistence__C0_cgm_only', 120, 'raw', 'low')             |      0.878 | 175.62  |

## Hypoglycemia onset risk
|   auroc |   auprc |   brier |   ece |   prevalence | run                                  |   window_min | recalibrated   |
|--------:|--------:|--------:|------:|-------------:|:-------------------------------------|-------------:|:---------------|
|   0.856 |   0.183 |   0.041 | 0.005 |        0.048 | sub15-real__chronos2__C0_cgm_only    |           60 | True           |
|   0.855 |   0.19  |   0.041 | 0.003 |        0.048 | sub15-real__lgbm__C0_cgm_only        |           60 | True           |
|   0.813 |   0.145 |   0.043 | 0.004 |        0.048 | sub15-real__persistence__C0_cgm_only |           60 | True           |

## Alarms (event level)
| run                                  |   sensitivity |   false_alarms_per_day |   median_lead_min |
|:-------------------------------------|--------------:|-----------------------:|------------------:|
| sub15-real__chronos2__C0_cgm_only    |          0.44 |                   3.65 |             35.92 |
| sub15-real__lgbm__C0_cgm_only        |          0.4  |                   2.4  |             34.61 |
| sub15-real__persistence__C0_cgm_only |          0.44 |                   4.61 |             35.99 |

## Error grids (% of points)
| run                                  |   horizon_min |   clarke_zA |   clarke_zB |   clarke_zC |   clarke_zD |   clarke_zE |   parkes_zA |   parkes_zB |   parkes_zC |   parkes_zD |   parkes_zE |
|:-------------------------------------|--------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|
| sub15-real__chronos2__C0_cgm_only    |            30 |        82.5 |        15.7 |         0.1 |         1.7 |         0   |        84.6 |        14.4 |         0.9 |         0   |           0 |
| sub15-real__chronos2__C0_cgm_only    |            60 |        63.3 |        32.6 |         0.5 |         3.5 |         0.1 |        67   |        29.7 |         3.1 |         0.2 |           0 |
| sub15-real__chronos2__C0_cgm_only    |           120 |        48.9 |        43.3 |         1.5 |         6.2 |         0.2 |        51.7 |        40.5 |         7   |         0.7 |           0 |
| sub15-real__lgbm__C0_cgm_only        |            30 |        83.6 |        13.7 |         0.1 |         2.6 |         0   |        85.5 |        13.5 |         1   |         0   |           0 |
| sub15-real__lgbm__C0_cgm_only        |            60 |        65.5 |        29.5 |         0.3 |         4.6 |         0.1 |        68.2 |        28.6 |         3.1 |         0.2 |           0 |
| sub15-real__lgbm__C0_cgm_only        |           120 |        50.7 |        41.1 |         0.4 |         7.8 |         0.1 |        51.6 |        40.9 |         7   |         0.5 |           0 |
| sub15-real__persistence__C0_cgm_only |            30 |        79.5 |        18.5 |         0.1 |         1.9 |         0   |        81.1 |        17.7 |         1.1 |         0   |           0 |
| sub15-real__persistence__C0_cgm_only |            60 |        61   |        34.3 |         0.9 |         3.5 |         0.3 |        64.3 |        31.9 |         3.5 |         0.2 |           0 |
| sub15-real__persistence__C0_cgm_only |           120 |        45.7 |        45.4 |         2.6 |         5.5 |         0.9 |        48.4 |        42.2 |         8.5 |         1   |           0 |

## Runtime
| run                                  |   ms_per_forecast |
|:-------------------------------------|------------------:|
| sub15-real__chronos2__C0_cgm_only    |             18.68 |
| sub15-real__lgbm__C0_cgm_only        |              1.28 |
| sub15-real__persistence__C0_cgm_only |              0    |
