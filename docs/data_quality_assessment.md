# EcoTrace — Data Quality Assessment

## 1. Assessment Scope

- **Data source:** OpenAQ API v3
- **Pollutant:** PM2.5
- **Unit:** µg/m³ (micrograms per cubic metre), verified from all four OpenAQ sensor metadata endpoints.
- **Location:** Ahmedabad, Gujarat, India
- **Time zone:** Asia/Kolkata (IST)
- **Assessment date:** 20 December 2026

This assessment examines hourly PM2.5 observations from four monitoring stations. It focuses on data completeness, basic measurement checks, temporal behaviour, and preliminary cross-station relationships.

## 2. Monitoring Stations and Data Provenance

| Monitoring station | OpenAQ location ID | Sensor ID | Reported owner |
|---|---:|---:|---|
| Maninagar | 5631 | 12235671 | GPCB |
| Chandkheda | 227536 | 12236558 | IITM |
| SAC ISRO Satellite | 228300 | 12236576 | IITM |
| Raikhad | 301387 | 12236549 | IITM |

**Data provider reported by OpenAQ:** CPCB for all four stations.

The owner and provider fields represent different metadata roles. GPCB and IITM are reported owners, while CPCB is the reported data provider. These metadata fields do not independently establish legal ownership or redistribution rights.

## 3. Thirty-Day Data Completeness Assessment

**Assessment window:** 20 November 2026 to 20 December 2026.

The assessment uses 720 expected hourly records per station.

| Station | Records | Missing | Completeness | Average coverage |
|---|---:|---:|---:|---:|
| Maninagar | 639 | 81 | 88.75% | 89.59% |
| Chandkheda | 629 | 91 | 87.36% | 82.63% |
| SAC ISRO | 590 | 130 | 81.94% | 89.19% |
| Raikhad | 620 | 100 | 86.11% | 89.64% |

Completeness is calculated as:

`(Available hourly records / Expected hourly records) × 100`

There were 70 hourly timestamps missing simultaneously across all four stations. The cause has not been established.

Maninagar had the highest record completeness, while Raikhad had the highest average hourly coverage among the available records.

Average coverage and record completeness are different measures and should not be interpreted interchangeably.

## 4. Measurement Quality Assessment

| Station | Minimum | Maximum | Mean | Median | 95th percentile | Low-coverage records |
|---|---:|---:|---:|---:|---:|---:|
| Maninagar | 17.5 | 283.0 | 64.43 | 61.8 | 100.0 | 109 |
| Chandkheda | 23.6 | 347.0 | 51.05 | 48.0 | 72.3 | 140 |
| SAC ISRO | 20.9 | 224.0 | 43.86 | 41.0 | 62.7 | 100 |
| Raikhad | 6.25 | 141.0 | 43.06 | 40.3 | 73.1 | 101 |

The following checks were performed:

- No zero or negative readings were found in the assessed records.
- No duplicate hourly timestamps were found.
- No OpenAQ records reported `hasFlags=true` in the corrected flag check.
- Low coverage is defined as hourly coverage below 75%.
- Percentiles are preliminary order-statistic estimates. Their calculation method must be standardized in the data-processing pipeline.

The absence of OpenAQ flags does not establish measurement accuracy or guarantee that observations are free from measurement errors.

## 5. Preliminary Temporal and Cross-Station Analysis

**Event window:** 24 November 2026, 18:00 IST to 26 November 2026, 06:00 IST.

A sharp PM2.5 increase was observed across the four stations during the evening of 24 November and the early hours of 25 November.

Peak timing and magnitude differed by station. Some missing observations occurred around the event peaks, so the temporal pattern should be interpreted cautiously.

### Pairwise Pearson Correlations

| Station pair | Correlation | Matched records |
|---|---:|---:|
| Maninagar – Chandkheda | 0.894 | 30 |
| Maninagar – SAC ISRO | 0.466 | 31 |
| Maninagar – Raikhad | 0.748 | 31 |
| Chandkheda – SAC ISRO | 0.807 | 34 |
| Chandkheda – Raikhad | 0.889 | 34 |
| SAC ISRO – Raikhad | 0.925 | 35 |

All four stations had 30 simultaneous hourly observations.

**Interpretation:** Positive pairwise correlations suggest synchronized temporal variation during this short event window. However, these exploratory correlations do not establish causation, pollution sources, or regional representativeness.

The short observation window, possible serial dependence, shared temporal trends, and common data-provider pathway may influence the observed relationships.

## 6. Data Limitations and Analytical Decisions

The following limitations and decisions apply to this assessment:

1. Missing hourly observations must remain missing unless a documented and justified imputation method is introduced.
2. Coverage must be retained as a quality attribute for every observation.
3. OpenAQ flag status must not be treated as proof of measurement validity.
4. Implausible sensor-lifetime coverage metadata encountered during earlier checks are excluded from the analysis.
5. Common missing timestamps may indicate a shared reporting or upstream availability issue, but the cause remains unknown.
6. Event-window correlations are exploratory because the sample is short and observations share a data-provider pathway.
7. Data licensing and redistribution permissions must be checked before publishing or sharing downloaded raw observations.
8. No final station-selection or machine-learning decision has been made.

## 7. Next Validation and Research Work

The following activities are planned before advanced analytics and machine-learning development:

- Verify API measurement units and sensor metadata.
- Review OpenAQ terms and relevant original data-provider licensing conditions.
- Preserve source, retrieval time, sensor ID, timestamp, measurement value, coverage, and flag metadata in the ingestion design.
- Repeat data-quality checks over a longer historical period before modelling.
- Standardize statistical calculations, including percentile methodology.
- Investigate recurring missing timestamps and potential reporting gaps.
- Keep measured observations, external estimates, and model predictions clearly separated.
- Evaluate station suitability using documented data-quality criteria before making modelling decisions.

## 8. Assessment Status and Publication Notes

**Status:** Preliminary assessment.

Results are based on exploratory API checks and have not undergone independent measurement validation.

This document records preliminary findings and data-quality considerations. It does not certify sensor accuracy, establish pollution sources, or support causal conclusions.

Raw environmental observations are retained locally and are not intended for inclusion in the public GitHub repository under the current project data-handling policy.

Any future publication of derived results must be reviewed against applicable source terms, attribution requirements, and redistribution conditions.
