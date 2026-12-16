# Fire weather index trends across British Columbia's six fire centres under the 2025 Canadian Forest Fire Danger Rating System

Seamus Murphy, ORCID 0000-0002-1792-0351.

Everything below is generated from the render of `01.manuscript/manuscript.qmd` by `05.scripts/build_readme.R`, which quotes the manuscript's own output files and computes nothing of its own.

## Abstract

In 2025, Canada revised the equations and weather input of its Fire Weather Index System. Published fire danger trends had been computed under earlier versions, as had the fixed index values at which agencies rated danger high or extreme. No study had tested whether these revisions changed those trends. This study used hourly records from 190 stations in the six fire centres of British Columbia, each holding 15 to 29 complete fire seasons between 1991 and 2025. Daily indices were computed under both versions from the 13:00 observation and under the 2025 version from hourly weather, giving three series. Trends in twelve metrics were estimated by Theil-Sen slope and Mann-Kendall test with Hamed and Rao's autocorrelation correction, and slope differences by moving-block bootstrap. Of 6,840 station trends, 5,994 were positive and 1,367 passed false discovery rate correction. No slope difference between series passed the correction, so the revision changed no trend detectably. Instead, the 2025 version added 8.2 days a season above a Fire Weather Index of 19 on the 13:00 observation, and hourly weather removed 12.0. The net fall of 3.8 days ranged by fire centre from 6.1 in Coastal to 0.7 in Northwest. Combining the two versions in one record would thus remove days caused by the revision rather than the weather. The earlier version narrowly predicted held-out daily ignitions best in all twelve comparisons. Fire danger trends could therefore be compared between the two versions, but counts of days above a fixed index value could not. 

## Figures

**Figure 1.** Fire centres and fire weather stations of British Columbia. Scale, 1:10,000,000; projection, BC Albers (EPSG:3005); fire centres, BC Wildfire Service (BC Wildfire Service, 2026b); points, the 190 stations analysed (BC Wildfire Service, 2026c); coastline, Natural Earth (Natural Earth, 2026). Map lines delineate study areas and do not necessarily depict accepted national boundaries.

![fig-study-area](03.outputs/figures/mfig-fig-study-area-1.png)

**Figure 2.** Change in days above fixed thresholds by fire centre. FFMC, Fine Fuel Moisture Code; FWI, Fire Weather Index; version, FWI1987 to FWI2025 on the 13:00 observation; input, 13:00 observation to hourly weather under FWI2025; net, FWI1987 on the 13:00 observation to FWI2025 on hourly weather; bars, 95% confidence intervals; open symbols, q ≥ 0.05.

![fig-trigger-days](03.outputs/figures/mfig-fig-trigger-days-1.png)

**Figure 3.** Ten days of the hourly Fine Fuel Moisture Code at Penticton RS, Kamloops Fire Centre, in August 2003, under FWI2025. One line was driven by the observed hourly weather and the other by the 13:00 observation alone. Both lines were FWI2025 on the same days, and they differed only in the weather input. The vertical lines marked 13:00 and 17:00 local daylight time (LDT). FWI1987 took its observation at 13:00 LDT, and 17:00 LDT was 16:00 local standard time, the hour of the daily value.

![fig-mechanism](03.outputs/figures/mfig-fig-mechanism-1.png)

**Figure 4.** Trends by fire centre, 1991 to 2025. FWI, Fire Weather Index; slope, median station Theil-Sen slope; bars, 95% confidence intervals; open symbols, q ≥ 0.05.

![fig-trends](03.outputs/figures/mfig-fig-trends-1.png)

## Tables

**Table 1.** Expected direction of each metric family and the literature it rested on.

| Metric family | Expected direction | Basis |
| :--- | :--- | :--- |
| Mean Fire Weather Index and seasonal severity rating, the Daily Severity Rating summed over the season | Positive trend in all three series; small difference in level between versions | Moisture deficit rising since breakpoints in 1999 in summer and 2011 in spring (Parisien et al., 2023, p. 3); rising May to October mean Fire Weather Index over western North America 1951 to 2021 in ERA5, the fifth reanalysis of the European Centre for Medium-Range Weather Forecasts, with “ERA5 FWI values decreasing into the 1980s before increasing into the current decade, making a linear trend analysis sensitive to endpoint selection” (Queen et al., 2025, p. 2); comparability of levels claimed in section 4.1 of Canadian Forest Service Fire Danger Group (2025) |
| Days above absolute thresholds, FFMC 91, FWI 19 and FWI 30 | Positive trend; steeper under FWI2025 than FWI1987; input resolution also moves the count | Faster litter drying than the 1977 hourly Fine Fuel Moisture Code (Canadian Forest Service Fire Danger Group, 2025, p. 18), and this study’s conjecture that FWI2025 also dried faster than the daily FWI1987 code; mostly positive trends where largest and significant in “potential fire spread days”, days with FWI above 19, over Canada 1979 to 2002 and the contiguous United States 1979 to 2015 (Jain et al., 2017, pp. 1009, 1011, 1013); extreme days sensitive to how the input weather is summarised (Herrera et al., 2013; Rodell et al., 2024), and the difference in their count between daily aggregates and noon weather had a trend of 0.22 to 0.39 days per decade (Matteo et al., 2025) |
| Days above each series’ own 90th and 95th percentiles | Positive trend; little difference between series; bias outside the base period | Percentile thresholds “sample the same part of the probability distribution” at each location, here in each series (Zhang et al., 2011, p. 855); days above the 95th percentile of an index rose with “increasing trends and change points for many parts of the world, including western North America” under a block bootstrap Mann-Kendall test (Richardson et al., 2022, p. 4); base-period inhomogeneity (Dunn and Morice, 2022; Zhang et al., 2005) |
| Mean Initial Spread Index and days above its own 95th percentile | Positive trend; little difference between series, because the new wind function acts only above 40 km h-1 | The fire weather day of Richardson et al. (2022), a day when a fire danger index exceeded its climatological 95th percentile; the wind function change “primarily relevant for extreme fire conditions” (Canadian Forest Service Fire Danger Group, 2025, p. 21) |
| Mean Duff Moisture Code and peak Drought Code | Positive trend; higher level under FWI2025 than FWI1987 at fixed input, and a different level under hourly input; trend unchanged | Per degree of warming, precipitation had to rise about 10% for the Duff Moisture Code and 5% for the Drought Code to hold the mean code unchanged (Flannigan et al., 2016, p. 59); over 1901 to 2002 western Canada “recorded a trend toward decreasing dryness” in the Monthly Drought Code, a form of the Drought Code computed from monthly weather (Girardin and Wotton, 2009); at fixed input, drying over each hour between sunrise and sunset in place of the monthly day length factors of FWI1987 (Canadian Forest Service Fire Danger Group, 2025, p. 20; Van Wagner, 1987a, pp. 12, 14); under hourly input, cumulative rain thresholds “will err to the dry side of fuel moisture” on “days where two rainfall events are spaced apart by more than six hours” (Canadian Forest Service Fire Danger Group, 2025, p. 21); the startup value moved the early season Drought Code (McElhinny et al., 2020) |
| Daily lightning, person-caused and all-cause ignitions | Positive association with daily danger; weaker for lightning without strike data | Daily fire occurrence in British Columbia (Magnussen and Taylor, 2012); strike data in lightning occurrence models (Wotton and Martell, 2005, pp. 1392, 1396); percentile analysis and logistic regression of fire days on an index (Andrews et al., 2003) |

**Table 2.** Weather record by fire centre. Seasons kept, seasons in which at least 95% of the 1 April to 30 September hours were observed and no gap exceeded 24 hours.

| Fire centre | Stations | Seasons kept, median (range) | Stations kept before 1998 | Elevation (m) |
| :--- | :--- | :--- | :--- | :--- |
| Cariboo | 24 | 19 (15–27) | 15 | 701–1,675 |
| Coastal | 27 | 20 (15–28) | 9 | 15–1,174 |
| Kamloops | 33 | 22 (16–29) | 21 | 408–1,683 |
| Northwest | 25 | 20 (15–29) | 9 | 55–1,086 |
| Prince George | 45 | 19 (15–27) | 10 | 375–1,873 |
| Southeast | 36 | 20 (15–29) | 14 | 609–1,647 |
| British Columbia | 190 | 20 (15–29) | 78 | 15–1,873 |

**Table 3.** Province trends in seasonal metrics, 1991 to 2025. Slope, median station Theil-Sen slope a season; 95% CI, joint moving-block bootstrap 95% confidence interval; positive, share of the 190 stations with a positive slope; BUI, Buildup Index; DC, Drought Code; DMC, Duff Moisture Code; FFMC, Fine Fuel Moisture Code; FWI, Fire Weather Index; ISI, Initial Spread Index; * q ≤ 0.05, false discovery rate within the twelve metrics of each series.

|  | FWI1987 on the 13:00 observation | FWI2025 on the 13:00 observation | FWI2025 on hourly weather |
| :--- | :--- | :--- | :--- |
| Metric | Unit | Slope [95% CI] | Positive (%) | Slope [95% CI] | Positive (%) | Slope [95% CI] | Positive (%) |
| Mean FWI | Index | 0.17 [0.06 ± 0.28]* | 93 | 0.18 [0.06 ± 0.31]* | 93 | 0.16 [0.05 ± 0.26]* | 93 |
| Seasonal severity rating | Index | 9.43 [3.37 ± 16.35]* | 95 | 12.04 [3.84 ± 20.33]* | 94 | 8.56 [2.63 ± 15.23]* | 92 |
| Peak BUI | Index | 1.19 [0.33 ± 1.92]* | 92 | 1.36 [0.25 ± 2.18]* | 92 | 1.23 [0.27 ± 2.05]* | 90 |
| Mean ISI | Index | 0.05 [0.01 ± 0.09]* | 90 | 0.04 [0.01 ± 0.10] | 87 | 0.04 [0.01 ± 0.09] | 89 |
| Mean DMC | Index | 0.52 [0.16 ± 0.75]* | 96 | 0.54 [0.13 ± 0.79]* | 95 | 0.40 [0.09 ± 0.62]* | 94 |
| Peak DC | Index | 2.84 [−0.33 ± 4.67] | 76 | 3.05 [−0.42 ± 4.94] | 76 | 2.91 [−0.47 ± 4.94] | 76 |
| Days above FFMC 91 | Days | 0.63 [0.17 ± 1.00]* | 94 | 0.62 [0.20 ± 1.05]* | 93 | 0.64 [0.15 ± 1.02]* | 93 |
| Days above FWI 19 | Days | 0.76 [0.25 ± 1.30]* | 91 | 0.81 [0.29 ± 1.53]* | 90 | 0.62 [0.21 ± 1.12]* | 89 |
| Days above FWI 30 | Days | 0.25 [0.00 ± 0.46] | 70 | 0.33 [0.03 ± 0.68] | 77 | 0.19 [0.00 ± 0.44] | 70 |
| Days FWI above own 90th percentile | Days | 0.48 [0.18 ± 0.90]* | 93 | 0.45 [0.15 ± 0.90] | 89 | 0.47 [0.13 ± 0.86]* | 92 |
| Days FWI above own 95th percentile | Days | 0.21 [0.06 ± 0.42]* | 84 | 0.21 [0.07 ± 0.44] | 87 | 0.22 [0.05 ± 0.43]* | 88 |
| Days ISI above own 95th percentile | Days | 0.18 [0.06 ± 0.48] | 81 | 0.18 [0.05 ± 0.45] | 82 | 0.19 [0.03 ± 0.47] | 78 |

**Table 4.** Province slope differences between series, 1991 to 2025. Difference, median station difference in Theil-Sen slope a season; 95% CI, joint moving-block bootstrap 95% confidence interval; q, false discovery rate within the twelve metrics of each contrast; version, FWI1987 to FWI2025 on the 13:00 observation; input, 13:00 observation to hourly weather under FWI2025; net, FWI1987 on the 13:00 observation to FWI2025 on hourly weather; BUI, Buildup Index; DC, Drought Code; DMC, Duff Moisture Code; FFMC, Fine Fuel Moisture Code; FWI, Fire Weather Index; ISI, Initial Spread Index.

|  | Version | Input | Net |
| :--- | :--- | :--- | :--- |
| Metric | Unit | Difference [95% CI] | q | Difference [95% CI] | q | Difference [95% CI] | q |
| Mean FWI | Index | 0.01 [0.00 ± 0.04] | 0.39 | −0.02 [−0.06 ± 0.00] | 0.39 | −0.01 [−0.03 ± 0.00] | 0.30 |
| Seasonal severity rating | Index | 1.36 [0.07 ± 3.65] | 0.39 | −2.50 [−4.76 ± −0.60] | 0.17 | −0.62 [−1.54 ± 0.01] | 0.30 |
| Peak BUI | Index | 0.13 [−0.07 ± 0.22] | 0.39 | 0.01 [−0.22 ± 0.08] | 1.00 | 0.15 [−0.14 ± 0.20] | 0.56 |
| Mean ISI | Index | 0.00 [0.00 ± 0.01] | 0.90 | 0.00 [−0.01 ± 0.01] | 1.00 | 0.00 [0.00 ± 0.01] | 0.84 |
| Mean DMC | Index | 0.03 [−0.03 ± 0.06] | 0.39 | −0.11 [−0.17 ± −0.03] | 0.084 | −0.08 [−0.14 ± −0.02] | 0.19 |
| Peak DC | Index | 0.19 [−0.17 ± 0.36] | 0.39 | 0.05 [−0.20 ± 0.21] | 1.00 | 0.23 [−0.21 ± 0.43] | 0.41 |
| Days above FFMC 91 | Days | 0.02 [−0.02 ± 0.10] | 0.73 | −0.02 [−0.12 ± 0.03] | 1.00 | 0.02 [−0.07 ± 0.08] | 0.84 |
| Days above FWI 19 | Days | 0.09 [0.00 ± 0.27] | 0.39 | −0.18 [−0.42 ± −0.04] | 0.27 | −0.10 [−0.20 ± −0.01] | 0.28 |
| Days above FWI 30 | Days | 0.07 [0.00 ± 0.17] | 0.39 | −0.09 [−0.22 ± 0.00] | 0.39 | 0.00 [−0.05 ± 0.00] | 1.00 |
| Days FWI above own 90th percentile | Days | −0.03 [−0.05 ± 0.04] | 0.39 | 0.01 [−0.11 ± 0.06] | 1.00 | −0.03 [−0.09 ± 0.01] | 0.60 |
| Days FWI above own 95th percentile | Days | 0.00 [−0.02 ± 0.03] | 0.90 | 0.01 [−0.05 ± 0.04] | 1.00 | 0.01 [−0.04 ± 0.03] | 0.84 |
| Days ISI above own 95th percentile | Days | 0.00 [−0.03 ± 0.02] | 0.90 | 0.00 [−0.06 ± 0.05] | 1.00 | 0.00 [−0.05 ± 0.04] | 0.96 |

**Table 5.** Detectable trends by metric, 1991 to 2025. Observed, median station Theil-Sen slope a season; detectable, median minimum detectable trend a season at 90% power; below detectable, share of station trends smaller than their own detectable trend; BUI, Buildup Index; DC, Drought Code; DMC, Duff Moisture Code; FFMC, Fine Fuel Moisture Code; FWI, Fire Weather Index; ISI, Initial Spread Index.

| Metric | Observed slope | Detectable trend | Below detectable (%) |
| :--- | :--- | :--- | :--- |
| Mean FWI | 0.17 | 0.36 | 93.2 |
| Seasonal severity rating | 9.89 | 25.48 | 95.1 |
| Peak BUI | 1.26 | 4.16 | 97.9 |
| Mean ISI | 0.04 | 0.10 | 88.1 |
| Mean DMC | 0.49 | 1.44 | 97.2 |
| Peak DC | 2.94 | 11.84 | 99.8 |
| Days above FFMC 91 | 0.63 | 1.18 | 91.0 |
| Days above FWI 19 | 0.75 | 1.72 | 93.7 |
| Days above FWI 30 | 0.26 | 1.15 | 97.7 |
| Days FWI above own 90th percentile | 0.47 | 1.40 | 97.0 |
| Days FWI above own 95th percentile | 0.22 | 1.00 | 99.3 |
| Days ISI above own 95th percentile | 0.18 | 0.63 | 95.3 |

