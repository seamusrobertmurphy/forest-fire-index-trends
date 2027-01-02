---
title: "Supplementary Material"
subtitle: "Fire weather index trends across British Columbia's six fire centres under the 2025 Canadian Forest Fire Danger Rating System"
---

Supporting methods and results for the comparison of FWI1987 and FWI2025 at 190 British Columbia fire weather stations.

# S1 Implementation Checks

FWI1987 was checked against the `cffdrs` package, version 1.9.2 [@wang2017cffdrs; @wang2026cffdrspkg], and against the components BC Wildfire Service computed operationally at these stations. FWI2025 was run in the reference implementation unmodified. Over the hourly Petawawa Research Forest test record, the hourly calculation reproduced the distributed standard output exactly in every one of its hours.

The coefficient that converted the Fine Fuel Moisture Code to a moisture content was printed as 147.2 by @vanwagner1987fwi [p. 4]. The Fortran listing of @vanwagner1985fortran [pp. 5, 14] printed the same value. This study's FWI1987 implementation took 147.2772, which was $59.5 \times 250 / 101$ and gave a moisture content of exactly 250 per cent at a code of zero. The `cffdrs` package and the reference implementation of FWI2025 both used that value, so a rounded constant would have added a difference of its own to the version comparison.

Over the 109 days of the Petawawa Research Forest test record, the FWI1987 implementation agreed with the R package cffdrs [@wang2017cffdrs] to within 5.4 × 10^−13^ across all seven components. That was machine precision, because the two were the same arithmetic, so the check confirmed the transcription and not the equations themselves.

At the 190 stations, against the FWI1987 codes BC Wildfire Service computed at the time, the weighted mean correlation over the 631,512 station-days of the kept seasons was 0.985. By component, the correlation ranged from 0.970 for the Drought Code to 0.996 for the Initial Spread Index. The one large disagreement was a mean absolute bias of 52 units in the Drought Code and 3.8 in the Buildup Index computed partly from it. No other component had a mean absolute bias above 1.7 units. BC Wildfire Service overwintered the Drought Code, keeping the previous autumn's value as the spring starting value, whereas this study restarted it at 15 on 1 April. The difference was one of convention, and on average it ran in the known direction that a restarted Drought Code was lower than an overwintered one. It affected every absolute Drought Code and Buildup Index value reported in the article but no comparison between the three series, which all restarted identically.

The Fine Fuel Moisture Code, on which the version comparison principally depended, correlated 0.9936 with the operational value.

Timestamps in the data mart were in Pacific Standard Time, UTC−8, year round. Across the archives of the 190 stations, the daily FWI1987 codes appeared at hour 12 in 1,367,873 records and at no other hour.

# S2 Summary Hour

The daily FWI2025 value was taken at 16:00 local standard time, the hour of @vanwagner1987fwi [p. 2], who wrote that the Fire Weather Index, though computed from noon readings, "really represents fire danger at its midafternoon peak, generally specified as 1600 hours". The 2008 weather guide gave that hour in standard time, writing that the daily code "assumes that daily peak conditions occur at 1600 h LST" [@lawson2008weather, p. 11]. The 2025 report let users take the daily value "at a specific time the user selects as 'peak burn,' or from the actual time at which peak fire behaviour would be expected" [@cffdg2025fwi2025, p. 8].

Across the kept seasons of the 190 stations, the daily maximum of the 24 hourly values was compared with the value at 16:00 local standard time. Taken as the daily value, the maximum raised every count in both FWI2025 series. On hourly weather, days above a Fine Fuel Moisture Code of 91 rose from 33.2 to 38.7 a season. Days above a Fire Weather Index of 19 rose from 38.6 to 47.0. On the 13:00 observation, the same counts rose from 33.8 to 35.0 and from 50.7 to 51.5. The daily maximum was not the primary summary, because part of the rise came from taking the largest of 24 values and not from the System.

# S3 Statistical Methods

The correction of @hamed1998mmk multiplied the variance of the test statistic by the ratio of the nominal to the effective sample size. The effective sample size was the number of independent seasons the correlated record was worth. A ratio above one raised the variance, and a ratio below one was set to one. The correction counted lags in observations rather than years, so across a gap left by the coverage rule it was understated.

The false discovery rate family was set at the station, because each trend was a question about one station's record. @benjamini2001dependency proved that the procedure of @benjamini1995fdr still controlled that rate under positive regression dependency, assumed here. Neighbouring stations shared weather, so tests in different families were positively dependent as well as tests within one.

The difference between two slopes was tested directly, not judged from the overlap of two slope intervals, because pairing removed "variability that is common to both time series" [@santer2000trenddiff, p. 7348]. The blocks of the slope intervals were 3 or 4 seasons long for station records of 15 to 29 seasons, the cube root of the record length rounded up [@kunsch1989bootstrap]. They were drawn in order of occurrence, so that a gap fell inside a block. Each resampled season kept its own year.

Seasonal mean Fire Weather Index stayed correlated between distant stations, with a median correlation of 0.86 within 50 km, 0.56 at 300 to 400 km and 0.17 at 800 to 1,200 km. Resampling stations as independent units would therefore have overstated the precision of a median.

The bootstrap of the fire centre and province medians used blocks of four consecutive seasons, by the rule of the slope intervals. Each of 2,000 resamples drew one sequence of seasons and applied it to every station, so the resampled medians kept the correlation between stations "without the necessity of explicitly modeling those cross correlations" [@wilks1997resampling, p. 75]. The interval was the 2.5th to 97.5th percentile of the 2,000 medians, and the *p* value was null-centred [@hall1991guidelines]. The resampled medians were centred on the observed median, and *p* was the share of them at least as far from it as the observed median was from zero.

The minimum detectable slope was divided by 0.93, this study's allowance for the lower efficiency of the Theil-Sen estimator against least squares under normal errors. It was then inflated for serial correlation by the factor @weatherhead1998detection derived for first-order autoregressive noise, $\sqrt{(1 + \phi) / (1 - \phi)}$. Here, $\phi$ was the lag-one autocorrelation of the residuals in season order, bounded between 0 and 0.9.

# S4 Fire Centres

Table S1. Change in days above absolute thresholds by fire centre. Cells, median station change in days a season with its joint moving-block bootstrap 95% confidence interval; version, FWI1987 to FWI2025 on the 13:00 observation; input, 13:00 observation to hourly weather under FWI2025; net, FWI1987 on the 13:00 observation to FWI2025 on hourly weather; FFMC, Fine Fuel Moisture Code; FWI, Fire Weather Index; \* *q* ≤ 0.05, \*\* *q* ≤ 0.01, \*\*\* *q* ≤ 0.001, false discovery rate within the three thresholds of each contrast.

|Fire centre      |Threshold          |Version                  |Input                        |Net                       |
|:----------------|:------------------|:------------------------|:----------------------------|:-------------------------|
|British Columbia |Days above FWI 19  |8.2 (7.1 to 8.7)\*\*\*   |−12.0 (−13.1 to −10.5)\*\*\* |−3.8 (−4.4 to −2.9)\*\*   |
|                 |Days above FWI 30  |3.8 (2.9 to 4.2)\*\*\*   |−4.5 (−5.1 to −3.2)\*\*\*    |−0.5 (−0.8 to −0.2)\*     |
|                 |Days above FFMC 91 |0.8 (0.6 to 1.2)\*\*\*   |−0.8 (−1.1 to −0.3)\*\*      |0.7 (0.2 to 0.9)\*\*      |
|Cariboo          |Days above FWI 19  |8.3 (6.9 to 9.5)\*\*\*   |−11.3 (−12.8 to −9.6)\*\*\*  |−2.9 (−4.1 to −1.8)\*\*   |
|                 |Days above FWI 30  |4.5 (3.6 to 5.3)\*\*\*   |−4.3 (−5.4 to −3.0)\*\*\*    |−0.2 (−0.6 to 0.4)        |
|                 |Days above FFMC 91 |−0.1 (−1.0 to 0.6)       |0.1 (−0.5 to 1.3)            |0.8 (0.0 to 1.5)          |
|Coastal          |Days above FWI 19  |3.7 (2.9 to 4.3)\*\*\*   |−10.2 (−11.9 to −8.5)\*\*\*  |−6.1 (−7.4 to −4.8)\*\*   |
|                 |Days above FWI 30  |1.6 (1.1 to 2.2)\*\*\*   |−2.3 (−3.1 to −1.5)\*\*\*    |−0.4 (−0.9 to −0.1)       |
|                 |Days above FFMC 91 |0.1 (−0.3 to 0.3)        |−0.8 (−1.2 to −0.2)\*\*      |0.1 (−0.9 to 0.2)         |
|Kamloops         |Days above FWI 19  |7.0 (6.5 to 8.1)\*\*\*   |−10.8 (−11.7 to −9.2)\*\*\*  |−3.7 (−4.3 to −2.8)\*\*\* |
|                 |Days above FWI 30  |3.4 (2.7 to 4.3)\*\*\*   |−4.8 (−5.9 to −3.4)\*\*\*    |−1.3 (−1.8 to −0.5)\*\*\* |
|                 |Days above FFMC 91 |−0.2 (−1.1 to 0.4)       |1.1 (0.4 to 1.8)\*\*\*       |1.1 (0.1 to 1.9)\*        |
|Northwest        |Days above FWI 19  |8.6 (6.7 to 9.6)\*\*\*   |−7.6 (−9.3 to −6.3)\*\*\*    |−0.7 (−1.0 to 0.3)        |
|                 |Days above FWI 30  |3.4 (1.8 to 3.8)\*\*\*   |−1.4 (−1.9 to −0.7)\*\*\*    |0.8 (0.4 to 1.2)\*\*\*    |
|                 |Days above FFMC 91 |0.0 (−0.4 to 0.7)        |0.9 (0.6 to 1.7)\*           |1.7 (0.8 to 2.8)\*\*\*    |
|Prince George    |Days above FWI 19  |10.6 (9.1 to 11.8)\*\*\* |−14.2 (−16.1 to −11.8)\*\*\* |−3.8 (−4.6 to −2.6)\*\*   |
|                 |Days above FWI 30  |4.4 (3.1 to 5.1)\*\*\*   |−4.7 (−5.7 to −3.2)\*\*\*    |−0.3 (−0.7 to 0.0)        |
|                 |Days above FFMC 91 |3.0 (2.2 to 3.5)\*\*\*   |−3.1 (−3.6 to −1.9)\*\*\*    |0.5 (−0.4 to 1.0)         |
|Southeast        |Days above FWI 19  |8.4 (7.7 to 9.1)\*\*\*   |−14.1 (−15.3 to −12.8)\*\*\* |−5.6 (−6.2 to −4.5)\*\*\* |
|                 |Days above FWI 30  |4.2 (3.5 to 4.9)\*\*\*   |−7.2 (−8.2 to −5.9)\*\*\*    |−2.6 (−3.7 to −1.9)\*\*\* |
|                 |Days above FFMC 91 |3.2 (2.5 to 3.8)\*\*\*   |−1.7 (−2.6 to −1.4)\*\*\*    |1.3 (0.1 to 1.7)\*        |

Table S2. Trends by fire centre, 1991 to 2025. Cells, median station Theil-Sen slope a season with its joint moving-block bootstrap 95% confidence interval; BUI, Buildup Index; DC, Drought Code; DMC, Duff Moisture Code; FFMC, Fine Fuel Moisture Code; FWI, Fire Weather Index; ISI, Initial Spread Index.

|Fire centre   |Metric                             |FWI1987 on the 13:00 observation |FWI2025 on the 13:00 observation |FWI2025 on hourly weather |
|:-------------|:----------------------------------|:--------------------------------|:--------------------------------|:-------------------------|
|Cariboo       |Mean FWI                           |0.17 (−0.01 to 0.32)             |0.21 (0.00 to 0.38)              |0.16 (−0.03 to 0.31)      |
|              |Summed Daily Severity Rating       |11.20 (−0.65 to 21.64)           |15.20 (−0.41 to 26.85)           |10.60 (−3.04 to 19.81)    |
|              |Peak BUI                           |0.74 (−1.58 to 1.78)             |0.83 (−1.88 to 2.06)             |0.60 (−1.79 to 1.74)      |
|              |Mean ISI                           |0.06 (0.00 to 0.10)              |0.06 (0.00 to 0.12)              |0.06 (0.00 to 0.10)       |
|              |Mean DMC                           |0.39 (−0.18 to 0.77)             |0.36 (−0.18 to 0.82)             |0.32 (−0.36 to 0.64)      |
|              |Peak DC                            |1.65 (−5.32 to 5.14)             |1.65 (−5.76 to 5.26)             |1.48 (−5.22 to 5.16)      |
|              |Days above FFMC 91                 |0.63 (0.00 to 1.05)              |0.73 (0.11 to 1.16)              |0.62 (0.00 to 1.06)       |
|              |Days above FWI 19                  |0.83 (0.01 to 1.57)              |1.10 (0.08 to 2.00)              |0.83 (−0.03 to 1.49)      |
|              |Days above FWI 30                  |0.38 (0.00 to 0.75)              |0.51 (0.00 to 1.08)              |0.36 (0.00 to 0.70)       |
|              |Days FWI above own 90th percentile |0.38 (−0.14 to 0.85)             |0.36 (−0.13 to 0.86)             |0.44 (−0.23 to 0.79)      |
|              |Days FWI above own 95th percentile |0.20 (−0.03 to 0.38)             |0.17 (−0.04 to 0.41)             |0.21 (−0.07 to 0.39)      |
|              |Days ISI above own 95th percentile |0.23 (0.00 to 0.47)              |0.22 (0.01 to 0.48)              |0.23 (−0.05 to 0.42)      |
|Coastal       |Mean FWI                           |0.17 (0.07 to 0.34)              |0.19 (0.07 to 0.36)              |0.16 (0.06 to 0.35)       |
|              |Summed Daily Severity Rating       |9.93 (3.23 to 20.95)             |10.26 (3.13 to 23.05)            |7.38 (2.55 to 19.15)      |
|              |Peak BUI                           |1.53 (0.34 to 3.49)              |1.45 (0.27 to 3.73)              |1.24 (0.16 to 3.67)       |
|              |Mean ISI                           |0.04 (0.01 to 0.10)              |0.04 (0.01 to 0.11)              |0.04 (0.01 to 0.11)       |
|              |Mean DMC                           |0.75 (0.22 to 1.24)              |0.73 (0.17 to 1.29)              |0.52 (0.12 to 1.01)       |
|              |Peak DC                            |2.79 (−1.12 to 8.19)             |3.03 (−1.57 to 7.97)             |3.11 (−0.93 to 8.57)      |
|              |Days above FFMC 91                 |0.34 (0.12 to 1.08)              |0.44 (0.12 to 1.00)              |0.44 (0.10 to 1.10)       |
|              |Days above FWI 19                  |1.00 (0.22 to 1.78)              |0.94 (0.27 to 1.97)              |0.60 (0.15 to 1.50)       |
|              |Days above FWI 30                  |0.06 (0.00 to 0.45)              |0.12 (0.00 to 0.60)              |0.02 (0.00 to 0.38)       |
|              |Days FWI above own 90th percentile |0.58 (0.21 to 1.60)              |0.55 (0.18 to 1.52)              |0.61 (0.21 to 1.50)       |
|              |Days FWI above own 95th percentile |0.28 (0.06 to 0.82)              |0.28 (0.10 to 0.81)              |0.21 (0.06 to 0.83)       |
|              |Days ISI above own 95th percentile |0.27 (0.09 to 0.74)              |0.26 (0.10 to 0.74)              |0.21 (0.05 to 0.75)       |
|Kamloops      |Mean FWI                           |0.16 (0.01 to 0.25)              |0.17 (0.02 to 0.29)              |0.14 (0.01 to 0.24)       |
|              |Summed Daily Severity Rating       |10.16 (0.24 to 19.18)            |12.33 (0.71 to 22.63)            |8.84 (−0.11 to 18.08)     |
|              |Peak BUI                           |1.07 (−0.66 to 1.81)             |1.08 (−0.90 to 1.99)             |1.26 (−0.97 to 2.05)      |
|              |Mean ISI                           |0.04 (0.00 to 0.09)              |0.04 (0.00 to 0.10)              |0.04 (−0.01 to 0.09)      |
|              |Mean DMC                           |0.53 (0.03 to 0.83)              |0.57 (−0.02 to 0.83)             |0.47 (−0.03 to 0.70)      |
|              |Peak DC                            |2.90 (−1.88 to 5.22)             |3.07 (−1.76 to 5.92)             |2.70 (−2.02 to 5.59)      |
|              |Days above FFMC 91                 |0.64 (0.00 to 1.23)              |0.67 (0.00 to 1.24)              |0.64 (−0.08 to 1.25)      |
|              |Days above FWI 19                  |0.75 (0.08 to 1.33)              |0.77 (0.00 to 1.43)              |0.64 (0.00 to 1.22)       |
|              |Days above FWI 30                  |0.50 (0.00 to 0.93)              |0.53 (0.00 to 1.06)              |0.40 (0.00 to 0.80)       |
|              |Days FWI above own 90th percentile |0.36 (0.00 to 0.74)              |0.39 (0.00 to 0.82)              |0.34 (−0.07 to 0.71)      |
|              |Days FWI above own 95th percentile |0.13 (0.00 to 0.33)              |0.17 (0.00 to 0.36)              |0.15 (−0.01 to 0.34)      |
|              |Days ISI above own 95th percentile |0.13 (−0.05 to 0.43)             |0.14 (−0.02 to 0.37)             |0.15 (−0.06 to 0.40)      |
|Northwest     |Mean FWI                           |0.15 (0.01 to 0.27)              |0.17 (0.01 to 0.31)              |0.16 (0.01 to 0.26)       |
|              |Summed Daily Severity Rating       |6.30 (0.78 to 13.18)             |9.03 (1.10 to 17.57)             |7.15 (0.80 to 14.07)      |
|              |Peak BUI                           |1.19 (−0.04 to 2.21)             |1.35 (−0.02 to 2.65)             |1.40 (0.18 to 2.65)       |
|              |Mean ISI                           |0.04 (0.00 to 0.09)              |0.05 (0.00 to 0.10)              |0.04 (0.00 to 0.10)       |
|              |Mean DMC                           |0.30 (−0.12 to 0.68)             |0.32 (−0.15 to 0.73)             |0.28 (−0.08 to 0.63)      |
|              |Peak DC                            |3.33 (−1.48 to 5.17)             |3.10 (−1.88 to 5.51)             |3.29 (−1.35 to 5.87)      |
|              |Days above FFMC 91                 |0.35 (0.12 to 0.74)              |0.36 (0.17 to 0.83)              |0.43 (0.11 to 1.00)       |
|              |Days above FWI 19                  |0.55 (0.12 to 1.10)              |0.75 (0.14 to 1.54)              |0.62 (0.08 to 1.08)       |
|              |Days above FWI 30                  |0.00 (0.00 to 0.14)              |0.19 (0.00 to 0.35)              |0.08 (0.00 to 0.25)       |
|              |Days FWI above own 90th percentile |0.45 (0.13 to 0.98)              |0.49 (0.05 to 1.00)              |0.51 (0.07 to 1.00)       |
|              |Days FWI above own 95th percentile |0.26 (0.00 to 0.52)              |0.22 (0.01 to 0.54)              |0.24 (0.01 to 0.53)       |
|              |Days ISI above own 95th percentile |0.17 (0.04 to 0.54)              |0.19 (0.00 to 0.51)              |0.14 (0.00 to 0.52)       |
|Prince George |Mean FWI                           |0.18 (−0.01 to 0.31)             |0.20 (−0.02 to 0.35)             |0.16 (−0.02 to 0.28)      |
|              |Summed Daily Severity Rating       |9.22 (0.37 to 16.35)             |12.04 (0.08 to 21.14)            |7.94 (−0.01 to 14.58)     |
|              |Peak BUI                           |1.56 (0.06 to 2.38)              |1.65 (−0.22 to 2.84)             |1.76 (−0.10 to 2.58)      |
|              |Mean ISI                           |0.05 (−0.01 to 0.10)             |0.05 (0.00 to 0.11)              |0.05 (0.00 to 0.09)       |
|              |Mean DMC                           |0.56 (−0.03 to 0.85)             |0.63 (−0.05 to 0.96)             |0.41 (−0.05 to 0.71)      |
|              |Peak DC                            |3.79 (−3.97 to 7.55)             |4.27 (−4.12 to 7.94)             |4.23 (−3.87 to 7.52)      |
|              |Days above FFMC 91                 |0.71 (0.00 to 1.25)              |0.70 (0.00 to 1.40)              |0.76 (0.00 to 1.25)       |
|              |Days above FWI 19                  |0.85 (0.00 to 1.56)              |1.00 (0.00 to 1.95)              |0.78 (0.06 to 1.31)       |
|              |Days above FWI 30                  |0.17 (0.00 to 0.33)              |0.28 (0.00 to 0.54)              |0.14 (0.00 to 0.31)       |
|              |Days FWI above own 90th percentile |0.70 (0.11 to 1.15)              |0.65 (0.09 to 1.18)              |0.70 (0.06 to 1.18)       |
|              |Days FWI above own 95th percentile |0.33 (0.06 to 0.53)              |0.27 (0.05 to 0.56)              |0.33 (0.03 to 0.59)       |
|              |Days ISI above own 95th percentile |0.23 (0.05 to 0.56)              |0.19 (0.03 to 0.50)              |0.27 (0.06 to 0.57)       |
|Southeast     |Mean FWI                           |0.16 (0.00 to 0.36)              |0.18 (0.01 to 0.38)              |0.17 (−0.02 to 0.33)      |
|              |Summed Daily Severity Rating       |12.59 (−0.61 to 27.73)           |13.65 (−0.74 to 30.96)           |10.13 (−2.15 to 25.45)    |
|              |Peak BUI                           |1.21 (−0.87 to 3.69)             |1.40 (−0.93 to 4.07)             |1.20 (−1.20 to 4.08)      |
|              |Mean ISI                           |0.04 (0.00 to 0.11)              |0.03 (−0.01 to 0.12)             |0.04 (0.00 to 0.11)       |
|              |Mean DMC                           |0.54 (−0.11 to 1.20)             |0.55 (−0.11 to 1.23)             |0.46 (−0.14 to 1.04)      |
|              |Peak DC                            |2.14 (−3.37 to 8.93)             |2.55 (−3.82 to 9.80)             |2.30 (−4.04 to 9.43)      |
|              |Days above FFMC 91                 |0.68 (0.00 to 1.32)              |0.66 (0.05 to 1.33)              |0.66 (0.00 to 1.29)       |
|              |Days above FWI 19                  |0.67 (−0.04 to 1.50)             |0.72 (−0.05 to 1.62)             |0.54 (−0.08 to 1.44)      |
|              |Days above FWI 30                  |0.48 (−0.08 to 1.21)             |0.34 (−0.07 to 1.35)             |0.33 (−0.08 to 1.00)      |
|              |Days FWI above own 90th percentile |0.34 (−0.09 to 1.05)             |0.29 (−0.10 to 1.02)             |0.34 (−0.10 to 1.02)      |
|              |Days FWI above own 95th percentile |0.18 (−0.02 to 0.50)             |0.17 (−0.02 to 0.47)             |0.22 (0.00 to 0.59)       |
|              |Days ISI above own 95th percentile |0.08 (−0.08 to 0.44)             |0.12 (−0.06 to 0.43)             |0.14 (−0.04 to 0.48)      |

# S5 Ignitions

![Figure S1. Ignitions by fire centre and cause, 1998 to 2025. Ignitions, incidents typed "Fire" between 1 May and 30 September; unknown, no recorded cause.](/Volumes/PortableSSD/Github/forest-fire-index-trends/03.outputs/figures/supp-figure-s1.png)

Table S3. Ignition models by fire centre, 1998 to 2025. Cells, rate ratio for ten units of Fire Weather Index with its 95% confidence interval, from negative binomial regression of daily ignition counts; 1 ha or more and 4 ha or more, ignitions of at least that recorded size.

|Fire centre   |Response                 |FWI1987 on the 13:00 observation |FWI2025 on the 13:00 observation |FWI2025 on hourly weather |
|:-------------|:------------------------|:--------------------------------|:--------------------------------|:-------------------------|
|Cariboo       |Lightning                |1.73 (1.60 to 1.87)              |1.69 (1.56 to 1.83)              |1.58 (1.47 to 1.70)       |
|              |Person                   |1.64 (1.55 to 1.74)              |1.63 (1.54 to 1.72)              |1.57 (1.50 to 1.65)       |
|              |All causes               |1.69 (1.61 to 1.78)              |1.68 (1.59 to 1.77)              |1.58 (1.51 to 1.66)       |
|              |All causes, 1 ha or more |2.02 (1.83 to 2.21)              |2.04 (1.86 to 2.24)              |1.91 (1.75 to 2.07)       |
|              |All causes, 4 ha or more |2.24 (1.98 to 2.53)              |2.24 (1.98 to 2.53)              |2.11 (1.90 to 2.35)       |
|Coastal       |Lightning                |1.97 (1.68 to 2.31)              |1.66 (1.41 to 1.96)              |1.52 (1.29 to 1.79)       |
|              |Person                   |1.91 (1.80 to 2.02)              |1.93 (1.82 to 2.04)              |1.88 (1.77 to 1.99)       |
|              |All causes               |2.03 (1.91 to 2.15)              |1.94 (1.82 to 2.06)              |1.86 (1.75 to 1.98)       |
|              |All causes, 1 ha or more |2.91 (2.53 to 3.34)              |2.66 (2.31 to 3.06)              |2.52 (2.20 to 2.88)       |
|              |All causes, 4 ha or more |3.03 (2.52 to 3.64)              |2.71 (2.26 to 3.26)              |2.56 (2.15 to 3.05)       |
|Kamloops      |Lightning                |1.67 (1.55 to 1.80)              |1.59 (1.46 to 1.72)              |1.42 (1.32 to 1.53)       |
|              |Person                   |1.64 (1.58 to 1.71)              |1.69 (1.62 to 1.75)              |1.58 (1.53 to 1.64)       |
|              |All causes               |1.69 (1.62 to 1.76)              |1.68 (1.61 to 1.75)              |1.54 (1.48 to 1.60)       |
|              |All causes, 1 ha or more |2.06 (1.92 to 2.21)              |2.13 (1.98 to 2.29)              |1.97 (1.85 to 2.10)       |
|              |All causes, 4 ha or more |2.10 (1.91 to 2.31)              |2.19 (1.99 to 2.41)              |2.04 (1.87 to 2.22)       |
|Northwest     |Lightning                |2.92 (2.47 to 3.44)              |2.70 (2.29 to 3.19)              |2.46 (2.11 to 2.86)       |
|              |Person                   |2.39 (2.14 to 2.68)              |2.44 (2.19 to 2.73)              |2.27 (2.05 to 2.51)       |
|              |All causes               |2.68 (2.42 to 2.97)              |2.63 (2.38 to 2.92)              |2.41 (2.19 to 2.65)       |
|              |All causes, 1 ha or more |2.91 (2.46 to 3.45)              |2.83 (2.39 to 3.36)              |2.57 (2.20 to 3.00)       |
|              |All causes, 4 ha or more |2.89 (2.33 to 3.57)              |2.85 (2.30 to 3.53)              |2.61 (2.15 to 3.17)       |
|Prince George |Lightning                |2.03 (1.86 to 2.21)              |1.81 (1.66 to 1.97)              |1.83 (1.67 to 2.00)       |
|              |Person                   |2.00 (1.88 to 2.12)              |1.96 (1.85 to 2.08)              |2.04 (1.93 to 2.16)       |
|              |All causes               |2.04 (1.93 to 2.16)              |1.88 (1.77 to 1.99)              |1.93 (1.82 to 2.05)       |
|              |All causes, 1 ha or more |2.12 (1.95 to 2.31)              |1.93 (1.77 to 2.10)              |2.00 (1.84 to 2.17)       |
|              |All causes, 4 ha or more |2.17 (1.96 to 2.39)              |1.98 (1.79 to 2.19)              |2.06 (1.87 to 2.28)       |
|Southeast     |Lightning                |1.58 (1.49 to 1.69)              |1.54 (1.44 to 1.65)              |1.38 (1.29 to 1.46)       |
|              |Person                   |1.64 (1.56 to 1.72)              |1.68 (1.60 to 1.77)              |1.61 (1.53 to 1.68)       |
|              |All causes               |1.59 (1.52 to 1.66)              |1.59 (1.52 to 1.66)              |1.45 (1.39 to 1.51)       |
|              |All causes, 1 ha or more |1.81 (1.68 to 1.95)              |1.82 (1.69 to 1.97)              |1.67 (1.56 to 1.80)       |
|              |All causes, 4 ha or more |1.81 (1.65 to 1.99)              |1.83 (1.67 to 2.02)              |1.70 (1.56 to 1.85)       |

# References

