# Results summary
scoring: real readings, alpha=0.1

## Accuracy (mean over patients)
|                                                   |   rmse |   mae |   mard |   wql |
|:--------------------------------------------------|-------:|------:|-------:|------:|
| ('native15-real__lgbm__C0_cgm_only', 30)          |  19.7  | 13.59 |  10.03 |  7.16 |
| ('native15-real__lgbm__C0_cgm_only', 60)          |  34    | 24.65 |  18.74 | 12.8  |
| ('native15-real__lgbm__C0_cgm_only', 120)         |  51.83 | 40.13 |  31.65 | 19.82 |
| ('native15-real__lgbm__C4_announced', 30)         |  19.63 | 13.67 |  10.18 |  7.08 |
| ('native15-real__lgbm__C4_announced', 60)         |  33.93 | 24.9  |  19.12 | 12.65 |
| ('native15-real__lgbm__C4_announced', 120)        |  52.03 | 40.53 |  32.05 | 19.82 |
| ('native15-real__lgbm_simaug__C4_announced', 30)  |  19.91 | 13.85 |  10.29 |  7.24 |
| ('native15-real__lgbm_simaug__C4_announced', 60)  |  34.76 | 25.58 |  19.66 | 13.06 |
| ('native15-real__lgbm_simaug__C4_announced', 120) |  52.93 | 41.1  |  32.48 | 20.29 |

## Accuracy by insulin delivery (CSII vs MDI)
|                                                   |   False |   True |
|:--------------------------------------------------|--------:|-------:|
| ('native15-real__lgbm__C0_cgm_only', 30)          |   20.41 |  19.14 |
| ('native15-real__lgbm__C0_cgm_only', 60)          |   35.7  |  32.66 |
| ('native15-real__lgbm__C0_cgm_only', 120)         |   53    |  50.9  |
| ('native15-real__lgbm__C4_announced', 30)         |   20.38 |  19.04 |
| ('native15-real__lgbm__C4_announced', 60)         |   35.06 |  33.03 |
| ('native15-real__lgbm__C4_announced', 120)        |   52.12 |  51.96 |
| ('native15-real__lgbm_simaug__C4_announced', 30)  |   20.5  |  19.45 |
| ('native15-real__lgbm_simaug__C4_announced', 60)  |   35.49 |  34.18 |
| ('native15-real__lgbm_simaug__C4_announced', 120) |   52.33 |  53.4  |

## 90% interval coverage / width
|                                                                             |   coverage |   width |
|:----------------------------------------------------------------------------|-----------:|--------:|
| ('native15-real__lgbm__C0_cgm_only', 30, 'aci', 'all')                      |      0.881 |  57.146 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'aci', 'low')                      |      0.874 |  53.185 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr', 'all')                      |      0.888 |  62.405 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr', 'low')                      |      0.884 |  60.772 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr_pooled', 'all')               |      0.9   |  60.37  |
| ('native15-real__lgbm__C0_cgm_only', 30, 'cqr_pooled', 'low')               |      0.917 |  56.924 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'all')             |      0.896 |  65.176 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_cqr', 'low')             |      0.886 |  61.225 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_pooled', 'all')          |      0.904 |  61.126 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'mondrian_pooled', 'low')          |      0.911 |  55.8   |
| ('native15-real__lgbm__C0_cgm_only', 30, 'raw', 'all')                      |      0.861 |  53.767 |
| ('native15-real__lgbm__C0_cgm_only', 30, 'raw', 'low')                      |      0.857 |  50.322 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'aci', 'all')                      |      0.869 | 105.383 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'aci', 'low')                      |      0.851 | 100.741 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr', 'all')                      |      0.899 | 115.394 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr', 'low')                      |      0.896 | 115.149 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr_pooled', 'all')               |      0.899 | 110.861 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'cqr_pooled', 'low')               |      0.916 | 107.757 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'all')             |      0.907 | 118.449 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_cqr', 'low')             |      0.885 | 109.895 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_pooled', 'all')          |      0.899 | 112.149 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'mondrian_pooled', 'low')          |      0.896 | 103.346 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'raw', 'all')                      |      0.85  |  98.238 |
| ('native15-real__lgbm__C0_cgm_only', 60, 'raw', 'low')                      |      0.835 |  95.134 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'aci', 'all')                     |      0.86  | 158.239 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'aci', 'low')                     |      0.836 | 149.087 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr', 'all')                     |      0.899 | 174.781 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr', 'low')                     |      0.879 | 170.05  |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr_pooled', 'all')              |      0.903 | 172.496 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'cqr_pooled', 'low')              |      0.886 | 163.92  |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'all')            |      0.9   | 179.616 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_cqr', 'low')            |      0.875 | 168.458 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_pooled', 'all')         |      0.901 | 172.482 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'mondrian_pooled', 'low')         |      0.863 | 154.399 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'raw', 'all')                     |      0.838 | 150.696 |
| ('native15-real__lgbm__C0_cgm_only', 120, 'raw', 'low')                     |      0.797 | 142.119 |
| ('native15-real__lgbm__C4_announced', 30, 'aci', 'all')                     |      0.876 |  54.888 |
| ('native15-real__lgbm__C4_announced', 30, 'aci', 'low')                     |      0.87  |  47.859 |
| ('native15-real__lgbm__C4_announced', 30, 'cqr', 'all')                     |      0.897 |  61.054 |
| ('native15-real__lgbm__C4_announced', 30, 'cqr', 'low')                     |      0.878 |  56.055 |
| ('native15-real__lgbm__C4_announced', 30, 'cqr_pooled', 'all')              |      0.906 |  59.412 |
| ('native15-real__lgbm__C4_announced', 30, 'cqr_pooled', 'low')              |      0.902 |  52.786 |
| ('native15-real__lgbm__C4_announced', 30, 'mondrian_cqr', 'all')            |      0.904 |  63.315 |
| ('native15-real__lgbm__C4_announced', 30, 'mondrian_cqr', 'low')            |      0.884 |  58.033 |
| ('native15-real__lgbm__C4_announced', 30, 'mondrian_pooled', 'all')         |      0.904 |  59.122 |
| ('native15-real__lgbm__C4_announced', 30, 'mondrian_pooled', 'low')         |      0.883 |  50.525 |
| ('native15-real__lgbm__C4_announced', 30, 'raw', 'all')                     |      0.857 |  51.383 |
| ('native15-real__lgbm__C4_announced', 30, 'raw', 'low')                     |      0.83  |  44.757 |
| ('native15-real__lgbm__C4_announced', 60, 'aci', 'all')                     |      0.865 |  97.237 |
| ('native15-real__lgbm__C4_announced', 60, 'aci', 'low')                     |      0.823 |  86.352 |
| ('native15-real__lgbm__C4_announced', 60, 'cqr', 'all')                     |      0.9   | 109.447 |
| ('native15-real__lgbm__C4_announced', 60, 'cqr', 'low')                     |      0.879 | 101.85  |
| ('native15-real__lgbm__C4_announced', 60, 'cqr_pooled', 'all')              |      0.906 | 106.769 |
| ('native15-real__lgbm__C4_announced', 60, 'cqr_pooled', 'low')              |      0.888 |  96.587 |
| ('native15-real__lgbm__C4_announced', 60, 'mondrian_cqr', 'all')            |      0.902 | 112.11  |
| ('native15-real__lgbm__C4_announced', 60, 'mondrian_cqr', 'low')            |      0.874 | 100.251 |
| ('native15-real__lgbm__C4_announced', 60, 'mondrian_pooled', 'all')         |      0.905 | 106.504 |
| ('native15-real__lgbm__C4_announced', 60, 'mondrian_pooled', 'low')         |      0.876 |  93.453 |
| ('native15-real__lgbm__C4_announced', 60, 'raw', 'all')                     |      0.839 |  90.745 |
| ('native15-real__lgbm__C4_announced', 60, 'raw', 'low')                     |      0.8   |  80.563 |
| ('native15-real__lgbm__C4_announced', 120, 'aci', 'all')                    |      0.847 | 145.365 |
| ('native15-real__lgbm__C4_announced', 120, 'aci', 'low')                    |      0.814 | 132.394 |
| ('native15-real__lgbm__C4_announced', 120, 'cqr', 'all')                    |      0.904 | 169.492 |
| ('native15-real__lgbm__C4_announced', 120, 'cqr', 'low')                    |      0.891 | 161.908 |
| ('native15-real__lgbm__C4_announced', 120, 'cqr_pooled', 'all')             |      0.907 | 165.413 |
| ('native15-real__lgbm__C4_announced', 120, 'cqr_pooled', 'low')             |      0.886 | 153.745 |
| ('native15-real__lgbm__C4_announced', 120, 'mondrian_cqr', 'all')           |      0.909 | 172.81  |
| ('native15-real__lgbm__C4_announced', 120, 'mondrian_cqr', 'low')           |      0.884 | 159.757 |
| ('native15-real__lgbm__C4_announced', 120, 'mondrian_pooled', 'all')        |      0.901 | 165.414 |
| ('native15-real__lgbm__C4_announced', 120, 'mondrian_pooled', 'low')        |      0.848 | 140.918 |
| ('native15-real__lgbm__C4_announced', 120, 'raw', 'all')                    |      0.807 | 134.468 |
| ('native15-real__lgbm__C4_announced', 120, 'raw', 'low')                    |      0.777 | 122.8   |
| ('native15-real__lgbm_simaug__C4_announced', 30, 'aci', 'all')              |      0.875 |  54.991 |
| ('native15-real__lgbm_simaug__C4_announced', 30, 'aci', 'low')              |      0.863 |  49.124 |
| ('native15-real__lgbm_simaug__C4_announced', 30, 'cqr', 'all')              |      0.904 |  62.25  |
| ('native15-real__lgbm_simaug__C4_announced', 30, 'cqr', 'low')              |      0.905 |  58.66  |
| ('native15-real__lgbm_simaug__C4_announced', 30, 'cqr_pooled', 'all')       |      0.902 |  59.91  |
| ('native15-real__lgbm_simaug__C4_announced', 30, 'cqr_pooled', 'low')       |      0.911 |  54.556 |
| ('native15-real__lgbm_simaug__C4_announced', 30, 'mondrian_cqr', 'all')     |      0.91  |  64.992 |
| ('native15-real__lgbm_simaug__C4_announced', 30, 'mondrian_cqr', 'low')     |      0.903 |  59.339 |
| ('native15-real__lgbm_simaug__C4_announced', 30, 'mondrian_pooled', 'all')  |      0.901 |  59.961 |
| ('native15-real__lgbm_simaug__C4_announced', 30, 'mondrian_pooled', 'low')  |      0.894 |  51.417 |
| ('native15-real__lgbm_simaug__C4_announced', 30, 'raw', 'all')              |      0.86  |  51.915 |
| ('native15-real__lgbm_simaug__C4_announced', 30, 'raw', 'low')              |      0.844 |  46.56  |
| ('native15-real__lgbm_simaug__C4_announced', 60, 'aci', 'all')              |      0.856 |  96.966 |
| ('native15-real__lgbm_simaug__C4_announced', 60, 'aci', 'low')              |      0.831 |  86.046 |
| ('native15-real__lgbm_simaug__C4_announced', 60, 'cqr', 'all')              |      0.904 | 112.443 |
| ('native15-real__lgbm_simaug__C4_announced', 60, 'cqr', 'low')              |      0.884 | 106.327 |
| ('native15-real__lgbm_simaug__C4_announced', 60, 'cqr_pooled', 'all')       |      0.898 | 107.616 |
| ('native15-real__lgbm_simaug__C4_announced', 60, 'cqr_pooled', 'low')       |      0.886 |  98.938 |
| ('native15-real__lgbm_simaug__C4_announced', 60, 'mondrian_cqr', 'all')     |      0.905 | 114.307 |
| ('native15-real__lgbm_simaug__C4_announced', 60, 'mondrian_cqr', 'low')     |      0.869 | 104.115 |
| ('native15-real__lgbm_simaug__C4_announced', 60, 'mondrian_pooled', 'all')  |      0.896 | 107.899 |
| ('native15-real__lgbm_simaug__C4_announced', 60, 'mondrian_pooled', 'low')  |      0.857 |  88.976 |
| ('native15-real__lgbm_simaug__C4_announced', 60, 'raw', 'all')              |      0.823 |  89.635 |
| ('native15-real__lgbm_simaug__C4_announced', 60, 'raw', 'low')              |      0.791 |  80.957 |
| ('native15-real__lgbm_simaug__C4_announced', 120, 'aci', 'all')             |      0.835 | 144.054 |
| ('native15-real__lgbm_simaug__C4_announced', 120, 'aci', 'low')             |      0.815 | 131.972 |
| ('native15-real__lgbm_simaug__C4_announced', 120, 'cqr', 'all')             |      0.903 | 170.593 |
| ('native15-real__lgbm_simaug__C4_announced', 120, 'cqr', 'low')             |      0.878 | 161.326 |
| ('native15-real__lgbm_simaug__C4_announced', 120, 'cqr_pooled', 'all')      |      0.902 | 162.378 |
| ('native15-real__lgbm_simaug__C4_announced', 120, 'cqr_pooled', 'low')      |      0.872 | 150.022 |
| ('native15-real__lgbm_simaug__C4_announced', 120, 'mondrian_cqr', 'all')    |      0.897 | 170.304 |
| ('native15-real__lgbm_simaug__C4_announced', 120, 'mondrian_cqr', 'low')    |      0.849 | 156.435 |
| ('native15-real__lgbm_simaug__C4_announced', 120, 'mondrian_pooled', 'all') |      0.899 | 163.772 |
| ('native15-real__lgbm_simaug__C4_announced', 120, 'mondrian_pooled', 'low') |      0.854 | 138.261 |
| ('native15-real__lgbm_simaug__C4_announced', 120, 'raw', 'all')             |      0.797 | 131.857 |
| ('native15-real__lgbm_simaug__C4_announced', 120, 'raw', 'low')             |      0.78  | 119.501 |

## Hypoglycemia onset risk
|   auroc |   auprc |   brier |   ece |   prevalence | run                                      |   window_min | recalibrated   |
|--------:|--------:|--------:|------:|-------------:|:-----------------------------------------|-------------:|:---------------|
|   0.857 |   0.186 |   0.044 | 0.004 |        0.052 | native15-real__lgbm__C0_cgm_only         |           60 | True           |
|   0.855 |   0.184 |   0.044 | 0.007 |        0.052 | native15-real__lgbm__C4_announced        |           60 | True           |
|   0.85  |   0.176 |   0.044 | 0.008 |        0.052 | native15-real__lgbm_simaug__C4_announced |           60 | True           |

## Alarms (event level)
| run                                      |   sensitivity |   false_alarms_per_day |   median_lead_min |
|:-----------------------------------------|--------------:|-----------------------:|------------------:|
| native15-real__lgbm__C0_cgm_only         |          0.98 |                   1.92 |             45.31 |
| native15-real__lgbm__C4_announced        |          0.98 |                   1.74 |             44.06 |
| native15-real__lgbm_simaug__C4_announced |          0.95 |                   1.5  |             42.19 |

## Error grids (% of points)
| run                                      |   horizon_min |   clarke_zA |   clarke_zB |   clarke_zC |   clarke_zD |   clarke_zE |   parkes_zA |   parkes_zB |   parkes_zC |   parkes_zD |   parkes_zE |
|:-----------------------------------------|--------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|------------:|
| native15-real__lgbm__C0_cgm_only         |            30 |        87.6 |        10.7 |         0.1 |         1.6 |         0   |        89.4 |        10.1 |         0.5 |         0   |           0 |
| native15-real__lgbm__C0_cgm_only         |            60 |        68.3 |        25.1 |         0.4 |         6.2 |         0.1 |        71.5 |        25.2 |         3.2 |         0.1 |           0 |
| native15-real__lgbm__C0_cgm_only         |           120 |        46.5 |        40.1 |         1   |        12   |         0.5 |        48.2 |        39.5 |        11.5 |         0.9 |           0 |
| native15-real__lgbm__C4_announced        |            30 |        87.7 |        10.7 |         0.1 |         1.5 |         0   |        89.6 |         9.8 |         0.5 |         0   |           0 |
| native15-real__lgbm__C4_announced        |            60 |        68.3 |        24.9 |         0.4 |         6.5 |         0.1 |        71.1 |        25.2 |         3.6 |         0.2 |           0 |
| native15-real__lgbm__C4_announced        |           120 |        45.8 |        41.1 |         0.9 |        11.9 |         0.3 |        47.8 |        40.9 |        10.3 |         0.9 |           0 |
| native15-real__lgbm_simaug__C4_announced |            30 |        87.5 |        10.8 |         0.1 |         1.6 |         0   |        89.3 |        10.2 |         0.5 |         0   |           0 |
| native15-real__lgbm_simaug__C4_announced |            60 |        67.4 |        25.4 |         0.4 |         6.7 |         0.1 |        70.7 |        24.9 |         4.2 |         0.1 |           0 |
| native15-real__lgbm_simaug__C4_announced |           120 |        45.9 |        41.3 |         1.3 |        11.2 |         0.3 |        47.3 |        41.3 |        10.3 |         1   |           0 |

## Runtime
| run                                      |   ms_per_forecast |
|:-----------------------------------------|------------------:|
| native15-real__lgbm__C0_cgm_only         |              0.52 |
| native15-real__lgbm__C4_announced        |              0.79 |
| native15-real__lgbm_simaug__C4_announced |              2.56 |
