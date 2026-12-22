# EcoTrace - Data Provenance and Licensing

- **Document type:** Data Provenance and Licensing
- **Project:** EcoTrace - Environmental Intelligence Platform
- **Geographic focus:** Ahmedabad, Gujarat, India
- **Assessment date:** 20 December 2026
- **Assessment status:** Preliminary exploratory assessment

---

## 1. Assessment Scope

This document records the initial data-quality investigation conducted for the environmental observations used in EcoTrace.

| Attribute | Details |
|---|---|
| Data access platform | OpenAQ API v3 |
| Primary pollutant | PM2.5 |
| Measurement unit | µg/m³ (micrograms per cubic metre) |
| Geographic coverage | Ahmedabad, Gujarat, India |
| Time zone | Asia/Kolkata (IST, UTC+05:30) |
| Observation frequency | Hourly |
| Monitoring locations | Four stations |
| Assessment date | 20 December 2026 |

The measurement unit was verified against the metadata returned by all four OpenAQ sensor endpoints.

The initial assessment focuses on:

- Observation completeness.
- Measurement distributions and descriptive statistics.
- Hourly coverage information.
- Duplicate and invalid-value checks.
- OpenAQ flag metadata.
- Preliminary temporal comparisons across monitoring locations.

The results are exploratory and are not an independent validation of the physical accuracy of the monitoring instruments.

## 2. Monitoring Stations and Data Provenance

The following four monitoring locations were included in the initial assessment.

| Monitoring station | OpenAQ location ID | Sensor ID | Reported owner |
|---|---:|---:|---|
| Maninagar | 5631 | 12235671 | Gujarat Pollution Control Board (GPCB) |
| Chandkheda | 227536 | 12236558 | Indian Institute of Tropical Meteorology (IITM) |
| SAC ISRO Satellite | 228300 | 12236576 | Indian Institute of Tropical Meteorology (IITM) |
| Raikhad | 301387 | 12236549 | Indian Institute of Tropical Meteorology (IITM) |

**Data provider reported by OpenAQ:** Central Pollution Control Board (CPCB) for all four locations.

The owner and provider fields represent organizational metadata reported by OpenAQ. They should not independently be interpreted as definitive legal confirmation of data ownership or redistribution permissions.

## 3. Thirty-Day Data Completeness Assessment

**Assessment window:** 20 November 2026 to 20 December 2026.

The assessment covers a 720-hour period, using an hourly observation frequency and a half-open time interval: 20 November 2026 at 00:00 IST up to, but not including, 20 December 2026 at 00:00 IST.

Expected observations per station: **720 hourly records**.

### 3.1 Completeness results

| Monitoring station | Available records | Missing records | Completeness | Average hourly coverage |
|---|---:|---:|---:|---:|
| Maninagar | 639 | 81 | 88.75% | 89.59% |
| Chandkheda | 629 | 91 | 87.36% | 82.63% |
| SAC ISRO Satellite | 590 | 130 | 81.94% | 89.19% |
| Raikhad | 620 | 100 | 86.11% | 89.64% |

Completeness was calculated as:

\[
\text{Completeness (\%)} =
\frac{\text{Available hourly records}}
{\text{Expected hourly records}} \times 100
\]

### 3.2 Common missing timestamps

A total of **70 hourly timestamps** were missing simultaneously across all four monitoring stations.

These common gaps indicate periods when observations were unavailable at every investigated location.

However, the available evidence does not establish whether these gaps resulted from:

- A shared upstream reporting issue.
- API or data-ingestion availability.
- Provider-side reporting interruptions.
- Other monitoring or data-transfer conditions.

The cause remains unknown and requires further investigation.

### 3.3 Preliminary interpretation

- Maninagar had the highest observation completeness at 88.75%.
- Chandkheda had the lowest average hourly coverage at 82.63%.
- Raikhad had the highest average hourly coverage at 89.64%.
- SAC ISRO Satellite had the lowest observation completeness at 81.94%.

Completeness and hourly coverage represent different quality attributes. A station can have relatively high completeness while individual available records have lower coverage.

No final station-selection decision has been made.

## 4. Measurement Quality Assessment

The following descriptive statistics were calculated from the available observations during the 30-day assessment period.

| Station | Minimum | Maximum | Mean | Median | 95th percentile | Low-coverage records |
|---|---:|---:|---:|---:|---:|---:|
| Maninagar | 17.5 | 283.0 | 64.43 | 61.8 | 100.0 | 109 |
| Chandkheda | 23.6 | 347.0 | 51.05 | 48.0 | 72.3 | 140 |
| SAC ISRO Satellite | 20.9 | 224.0 | 43.86 | 41.0 | 62.7 | 100 |
| Raikhad | 6.25 | 141.0 | 43.06 | 40.3 | 73.1 | 101 |

All measurement values are expressed in µg/m³.

### 4.1 Validation checks

The following checks were performed:

| Quality check | Preliminary result |
|---|---|
| Negative measurements | None found |
| Zero measurements | None found |
| Duplicate hourly timestamps | None found |
| OpenAQ records with `hasFlags = true` | None found |
| Low-coverage records | Identified at all four stations |

### 4.2 Hourly coverage

Low coverage was defined as hourly coverage below 75%.

| Station | Records below 75% coverage |
|---|---:|
| Maninagar | 109 |
| Chandkheda | 140 |
| SAC ISRO Satellite | 100 |
| Raikhad | 101 |

Hourly coverage is retained as a quality attribute rather than being discarded after data retrieval.

Records with lower coverage may represent less complete hourly measurement periods and should be considered during subsequent analysis.

### 4.3 Statistical interpretation

The reported minimum, maximum, mean, median, and 95th percentile provide an initial description of the measurement distributions.

The 95th percentile values are preliminary order-statistic estimates. The exact percentile calculation convention must be standardized and documented in the production analysis pipeline before results are treated as final.

The maximum values indicate observations that warrant further investigation. They should not automatically be classified as invalid measurements or genuine pollution events.

### 4.4 OpenAQ flags

No records reported `hasFlags = true` in the corrected flag check.

This indicates that no OpenAQ flag was reported for the assessed observations.

However, the absence of OpenAQ flags does not establish that the measurements are accurate, complete, or independently validated.

## 5. Preliminary Temporal and Cross-Station Analysis

A short event-window investigation was conducted to examine whether the four monitoring stations displayed similar temporal variation.

**Analysis window:** 24 November 2026, 18:00 IST to 26 November 2026, 06:00 IST.

A sharp increase in PM2.5 observations was observed across the four monitoring stations during the evening of 24 November and the early hours of 25 November.

Peak timing and magnitude differed between stations, followed by a general decline.

This pattern is treated as a preliminary observation rather than confirmation of a specific regional pollution event.

### 5.1 Pairwise Pearson correlation

Pearson correlation coefficients were calculated using matched hourly observations for each station pair.

| Station pair | Pearson correlation (r) | Matched hourly observations |
|---|---:|---:|
| Maninagar – Chandkheda | 0.894 | 30 |
| Maninagar – SAC ISRO Satellite | 0.466 | 31 |
| Maninagar – Raikhad | 0.748 | 31 |
| Chandkheda – SAC ISRO Satellite | 0.807 | 34 |
| Chandkheda – Raikhad | 0.889 | 34 |
| SAC ISRO Satellite – Raikhad | 0.925 | 35 |

All four stations had **30 simultaneous hourly observations** during the investigated window.

### 5.2 Interpretation and limitations

The positive correlation coefficients indicate that the paired observations generally exhibited positive temporal relationships during this short period.

However, these results must be interpreted cautiously because:

- The event window is relatively short.
- Pairwise sample sizes differ.
- Missing observations reduce the number of matched records.
- Shared temporal trends can influence correlation values.
- All four locations have the same reported OpenAQ data provider.
- Serial dependence in hourly observations may affect statistical interpretation.

The correlations do not establish:

- Causation between monitoring locations.
- A specific pollution source.
- The geographical origin of the observed increase.
- Independent confirmation of measurements.
- Regional representativeness of the observed pattern.

Further analysis over longer historical periods is required before drawing stronger conclusions.

## 6. Data Limitations and Analytical Decisions

The following limitations and decisions have been documented.

1. **Missing observations:** Missing hourly records must remain missing unless a documented and justified imputation method is introduced.

2. **Coverage information:** Hourly coverage should be retained as a quality attribute for each observation.

3. **OpenAQ flags:** Flag status must not be treated as proof of measurement validity or accuracy.

4. **Sensor metadata:** Some sensor-level lifetime coverage fields returned implausible percentages during earlier investigations. These metadata values have been excluded from the current analysis.

5. **Common missing timestamps:** Shared missing timestamps may indicate a common reporting or upstream availability issue, but the cause has not been established.

6. **Short event window:** Event-window correlations are exploratory and should not be generalized to longer periods or other environmental conditions.

7. **Data provenance:** Provider, owner, sensor, retrieval-time, and source information must be retained in the ingestion design.

8. **Licensing:** Raw observations remain local. Applicable OpenAQ terms and underlying provider conditions must be reviewed before redistribution or publication of outputs that may reproduce substantial source data.

9. **Station selection:** No monitoring station has been permanently excluded or selected based solely on this preliminary assessment.

10. **Machine learning:** No final feature-selection, model-selection, or forecasting decision has been made from these preliminary statistics.

## 7. Next Validation and Research Work

The following activities are planned for subsequent EcoTrace development stages.

### 7.1 Data engineering and validation

- Implement a reproducible API ingestion pipeline.
- Validate timestamps, units, sensor identifiers, and measurement values.
- Standardize missing-value and duplicate-record handling.
- Preserve hourly coverage and flag metadata.
- Record data retrieval timestamps and source information.

### 7.2 Statistical analysis

- Extend the assessment to longer historical periods.
- Standardize percentile calculation methods.
- Examine temporal distributions and seasonal patterns.
- Investigate extreme observations using documented quality rules.
- Evaluate station-level and cross-station variability.

### 7.3 Machine-learning preparation

- Establish time-aware training, validation, and test splits.
- Avoid random splitting where it would introduce temporal leakage.
- Evaluate missing-data strategies before model training.
- Keep measured observations, external estimates, and model predictions clearly separated.
- Establish suitable evaluation metrics before selecting forecasting models.

### 7.4 Reproducibility

- Implement automated data-quality checks.
- Maintain documented analysis procedures.
- Record software and dependency versions.
- Ensure that analytical results can be reproduced using locally retrieved data.

## 8. Assessment Status and Publication Notes

- **Assessment status:** Preliminary exploratory assessment

The findings are based on exploratory API retrieval and analysis performed on 20 December 2026. They have not undergone independent instrument calibration or measurement validation.

### Current project data policy

| Component | Current handling |
|---|---|
| Source code and analytical methods | Public GitHub repository |
| Data-quality documentation | Public GitHub repository |
| Raw downloaded observations | Local storage only |
| API credentials | Local `.env` file only |
| Synthetic test data | May be published |
| Analytical summaries and visualizations | Subject to applicable data terms |
| Public production deployment | Not planned |

This document records preliminary findings and methodological decisions. Numerical results may be revised as the ingestion, validation, and analysis pipelines become standardized.

---

*EcoTrace is an educational and independent Data Science research project. This assessment is exploratory and should not be interpreted as an official air-quality report, regulatory determination, or independent validation of monitoring instruments.*