# Fire weather index trends across British Columbia's six fire centres under the 2025 Canadian Forest Fire Danger Rating System

Seamus Murphy, ORCID 0000-0002-1792-0351.

Everything below is generated from the render of `01.manuscript/manuscript.qmd` by `05.scripts/build_readme.R`, which quotes the manuscript's own output files and computes nothing of its own.

## Abstract

In 2025, Canada revised the equations and weather input of its Fire Weather Index System. Published fire danger trends had been computed under earlier versions, as had the absolute index values at which agencies rated danger high or extreme. No published study had tested whether the revision changed those trends. This study used hourly records from 190 stations in British Columbia's six fire centres, each holding 15 to 29 complete fire seasons between 1991 and 2025. Daily indices were computed under both versions from the 13:00 observation and under the 2025 version from hourly weather, giving three series. Trends in twelve metrics were estimated by Theil-Sen slope and Mann-Kendall test with Hamed and Rao's autocorrelation correction, and slope differences from paired season differences. Of 6,840 station trends, 5,994 were positive and 1,046 passed false discovery rate correction. The 2025 version added 8.2 days a season above a Fire Weather Index of 19 on the 13:00 observation, and hourly weather removed 12.0. It also steepened that count's trend by 0.10 days a season, and hourly weather flattened it by 0.22, each with p below 0.01. The net fall of 3.8 days ranged by fire centre from 6.1 in Coastal to 0.7 in Northwest. A record joining the earlier version to hourly 2025 values would fall because of the revision, not the weather. The earlier version gave the highest held-out log likelihood in all twelve ignition comparisons. Counts of days above absolute index values, and two of their trends, differed between versions. 

## Figures

**Figure 1.** Fire centres and fire weather stations of British Columbia. Scale, 1:10,000,000; projection, BC Albers (EPSG:3005); fire centres, BC Wildfire Service (BC Wildfire Service, 2026b); points, the 190 stations analysed (BC Wildfire Service, 2026c); coastline, Natural Earth (Natural Earth, 2026). Map lines delineate study areas and do not necessarily depict accepted national boundaries.

![fig-study-area](03.outputs/figures/mfig-fig-study-area-1.png)

**Figure 2.** Ten days of the hourly Fine Fuel Moisture Code under FWI2025 at Penticton RS, Kamloops Fire Centre, in August 2003. One line was computed from the observed hourly weather and the other from the 13:00 observation alone. The vertical lines marked 13:00 and 17:00 local daylight time (LDT). FWI1987 took its observation at 13:00 LDT, and 17:00 LDT was 16:00 local standard time, the hour of the daily value.

![fig-mechanism](03.outputs/figures/mfig-fig-mechanism-1.png)

**Figure 3.** Change in days above absolute thresholds by fire centre. FFMC, Fine Fuel Moisture Code; FWI, Fire Weather Index; version, FWI1987 to FWI2025 on the 13:00 observation; input, 13:00 observation to hourly weather under FWI2025; net, FWI1987 on the 13:00 observation to FWI2025 on hourly weather; bars, 95% confidence intervals; open symbols, q ≥ 0.05.

![fig-trigger-days](03.outputs/figures/mfig-fig-trigger-days-1.png)

**Figure 4.** Trends by fire centre, 1991 to 2025. FWI, Fire Weather Index; slope, median station Theil-Sen slope; bars, 95% confidence intervals; open symbols, q ≥ 0.05.

![fig-trends](03.outputs/figures/mfig-fig-trends-1.png)

## Tables

**Table 1.** Expected direction of each group of metrics and the literature it rested on.

<table>
<thead>
<tr><th width="576" align="left">Metrics</th><th width="716" align="left">Expected direction</th><th width="2000" align="left">Basis</th></tr>
</thead>
<tbody>
<tr><td align="left">Mean Fire Weather Index and summed Daily Severity Rating</td><td align="left">Positive trend in all three series; small difference in level between versions</td><td align="left">Moisture deficit rising since breakpoints in 1999 in summer and 2011 in spring (Parisien et al., 2023, p. 3); rising May to October mean Fire Weather Index over western North America 1951 to 2021 in ERA5, the fifth reanalysis of the European Centre for Medium-Range Weather Forecasts, with “ERA5 FWI values decreasing into the 1980s before increasing into the current decade, making a linear trend analysis sensitive to endpoint selection” (Queen et al., 2025, p. 2); comparability of levels claimed in section 4.1 of Canadian Forest Service Fire Danger Group (2025)</td></tr>
<tr><td align="left">Days above absolute thresholds, FFMC 91, FWI 19 and FWI 30</td><td align="left">Positive trend; steeper under FWI2025 than FWI1987; input resolution also moved the count</td><td align="left">Faster litter drying than the 1977 hourly Fine Fuel Moisture Code (Canadian Forest Service Fire Danger Group, 2025, p. 18), and this study’s conjecture that FWI2025 also dried faster than the daily FWI1987 code; mostly positive trends where largest and significant in “potential fire spread days”, days with FWI above 19, over Canada 1979 to 2002 and the contiguous United States 1979 to 2015, though negative over much of southern British Columbia (Jain et al., 2017, pp. 1009, 1011, 1013); extreme days sensitive to how the input weather was summarised (Herrera et al., 2013; Rodell et al., 2024), and the difference in their count between daily aggregates and noon weather had a trend of 0.22 to 0.39 days per decade (Matteo et al., 2025)</td></tr>
<tr><td align="left">Days above each series’ own 90th and 95th percentiles</td><td align="left">Positive trend; little difference between series; bias outside the base period</td><td align="left">Percentile thresholds “sample the same part of the probability distribution” at each location, here in each series (Zhang et al., 2011, p. 855); days above the 95th percentile of an index rose with “increasing trends and change points for many parts of the world, including western North America” under a block bootstrap Mann-Kendall test (Richardson et al., 2022, p. 4); base-period inhomogeneity (Dunn and Morice, 2022; Zhang et al., 2005)</td></tr>
<tr><td align="left">Mean Initial Spread Index and days above its own 95th percentile</td><td align="left">Positive trend; little difference between series, because the new wind function acted only above 40 km h-1</td><td align="left">The fire weather day of Richardson et al. (2022), a day when a fire danger index exceeded its climatological 95th percentile; the wind function change “primarily relevant for extreme fire conditions” (Canadian Forest Service Fire Danger Group, 2025, p. 21)</td></tr>
<tr><td align="left">Mean Duff Moisture Code, peak Drought Code and peak Buildup Index, computed from the two codes</td><td align="left">Positive trend; higher level under FWI2025 than FWI1987 at fixed input, and a different level under hourly input; trend unchanged</td><td align="left">Per degree of warming, precipitation had to rise about 10% for the Duff Moisture Code and 5% for the Drought Code to hold the mean code unchanged (Flannigan et al., 2016, p. 59); over 1901 to 2002 western Canada “recorded a trend toward decreasing dryness” in the Monthly Drought Code, a form of the Drought Code computed from monthly weather (Girardin and Wotton, 2009); at fixed input, drying over each hour between sunrise and sunset in place of the monthly day length factors of FWI1987 (Canadian Forest Service Fire Danger Group, 2025, p. 20; Van Wagner, 1987a, pp. 12, 14); under hourly input, cumulative rain thresholds “will err to the dry side of fuel moisture” on “days where two rainfall events are spaced apart by more than six hours” (Canadian Forest Service Fire Danger Group, 2025, p. 21); the startup value moved the early season Drought Code (McElhinny et al., 2020)</td></tr>
<tr><td align="left">Daily lightning, person-caused and all-cause ignitions</td><td align="left">Positive association with daily danger; weaker for lightning without strike data</td><td align="left">Daily fire occurrence in British Columbia (Magnussen and Taylor, 2012); strike data in lightning occurrence models (Wotton and Martell, 2005, pp. 1392, 1396); percentile analysis and logistic regression of fire days on an index (Andrews et al., 2003)</td></tr>
</tbody>
</table>

**Table 2.** Weather record by fire centre. Seasons kept, seasons in which at least 95% of the 1 April to 30 September hours were observed and no gap exceeded 24 hours.

<table>
<thead>
<tr><th width="264" align="left">Fire centre</th><th width="232" align="left">Stations</th><th width="2000" align="left">Seasons kept, median (range)</th><th width="300" align="left">Stations kept before 1998</th><th width="252" align="left">Elevation (m)</th></tr>
</thead>
<tbody>
<tr><td align="left">Cariboo</td><td align="left">24</td><td align="left">19 (15–27)</td><td align="left">15</td><td align="left">701–1,675</td></tr>
<tr><td align="left">Coastal</td><td align="left">27</td><td align="left">20 (15–28)</td><td align="left">9</td><td align="left">15–1,174</td></tr>
<tr><td align="left">Kamloops</td><td align="left">33</td><td align="left">22 (16–29)</td><td align="left">21</td><td align="left">408–1,683</td></tr>
<tr><td align="left">Northwest</td><td align="left">25</td><td align="left">20 (15–29)</td><td align="left">9</td><td align="left">55–1,086</td></tr>
<tr><td align="left">Prince George</td><td align="left">45</td><td align="left">19 (15–27)</td><td align="left">10</td><td align="left">375–1,873</td></tr>
<tr><td align="left">Southeast</td><td align="left">36</td><td align="left">20 (15–29)</td><td align="left">14</td><td align="left">609–1,647</td></tr>
<tr><td align="left">British Columbia</td><td align="left">190</td><td align="left">20 (15–29)</td><td align="left">78</td><td align="left">15–1,873</td></tr>
</tbody>
</table>

**Table 3.** Province trends in seasonal metrics, 1991 to 2025. Slope, median station Theil-Sen slope a season; 95% CI, joint moving-block bootstrap 95% confidence interval; positive, share of the 190 stations with a positive slope; BUI, Buildup Index; DC, Drought Code; DMC, Duff Moisture Code; FFMC, Fine Fuel Moisture Code; FWI, Fire Weather Index; ISI, Initial Spread Index; * q ≤ 0.05, false discovery rate within the twelve metrics of each series.

<table>
<thead>
<tr><th colspan="2" align="center"></th><th colspan="2" align="center">FWI1987 on the 13:00 observation</th><th colspan="2" align="center">FWI2025 on the 13:00 observation</th><th colspan="2" align="center">FWI2025 on hourly weather</th></tr>
<tr><th width="2000" align="left">Metric</th><th width="220" align="left">Unit</th><th width="284" align="left">Slope (95% CI)</th><th width="248" align="left">Positive (%)</th><th width="288" align="left">Slope (95% CI)</th><th width="248" align="left">Positive (%)</th><th width="284" align="left">Slope (95% CI)</th><th width="248" align="left">Positive (%)</th></tr>
</thead>
<tbody>
<tr><td align="left">Mean FWI</td><td align="left">Index</td><td align="left">0.17 (0.06 to 0.28)*</td><td align="left">93</td><td align="left">0.18 (0.06 to 0.31)*</td><td align="left">93</td><td align="left">0.16 (0.05 to 0.26)*</td><td align="left">93</td></tr>
<tr><td align="left">Summed Daily Severity Rating</td><td align="left">Index</td><td align="left">9.43 (3.37 to 16.35)*</td><td align="left">95</td><td align="left">12.04 (3.84 to 20.33)*</td><td align="left">94</td><td align="left">8.56 (2.63 to 15.23)*</td><td align="left">92</td></tr>
<tr><td align="left">Peak BUI</td><td align="left">Index</td><td align="left">1.19 (0.33 to 1.92)*</td><td align="left">92</td><td align="left">1.36 (0.25 to 2.18)*</td><td align="left">92</td><td align="left">1.23 (0.27 to 2.05)*</td><td align="left">90</td></tr>
<tr><td align="left">Mean ISI</td><td align="left">Index</td><td align="left">0.05 (0.01 to 0.09)*</td><td align="left">90</td><td align="left">0.04 (0.01 to 0.10)</td><td align="left">87</td><td align="left">0.04 (0.01 to 0.09)</td><td align="left">89</td></tr>
<tr><td align="left">Mean DMC</td><td align="left">Index</td><td align="left">0.52 (0.16 to 0.75)*</td><td align="left">96</td><td align="left">0.54 (0.13 to 0.79)*</td><td align="left">95</td><td align="left">0.40 (0.09 to 0.62)*</td><td align="left">94</td></tr>
<tr><td align="left">Peak DC</td><td align="left">Index</td><td align="left">2.84 (−0.33 to 4.67)</td><td align="left">76</td><td align="left">3.05 (−0.42 to 4.94)</td><td align="left">76</td><td align="left">2.91 (−0.47 to 4.94)</td><td align="left">76</td></tr>
<tr><td align="left">Days above FFMC 91</td><td align="left">Days</td><td align="left">0.63 (0.17 to 1.00)*</td><td align="left">94</td><td align="left">0.62 (0.20 to 1.05)*</td><td align="left">93</td><td align="left">0.64 (0.15 to 1.02)*</td><td align="left">93</td></tr>
<tr><td align="left">Days above FWI 19</td><td align="left">Days</td><td align="left">0.76 (0.25 to 1.30)*</td><td align="left">91</td><td align="left">0.81 (0.29 to 1.53)*</td><td align="left">90</td><td align="left">0.62 (0.21 to 1.12)*</td><td align="left">89</td></tr>
<tr><td align="left">Days above FWI 30</td><td align="left">Days</td><td align="left">0.25 (0.00 to 0.46)</td><td align="left">70</td><td align="left">0.33 (0.03 to 0.68)</td><td align="left">77</td><td align="left">0.19 (0.00 to 0.44)</td><td align="left">70</td></tr>
<tr><td align="left">Days FWI above own 90th percentile</td><td align="left">Days</td><td align="left">0.48 (0.18 to 0.90)*</td><td align="left">93</td><td align="left">0.45 (0.15 to 0.90)</td><td align="left">89</td><td align="left">0.47 (0.13 to 0.86)*</td><td align="left">92</td></tr>
<tr><td align="left">Days FWI above own 95th percentile</td><td align="left">Days</td><td align="left">0.21 (0.06 to 0.42)*</td><td align="left">84</td><td align="left">0.21 (0.07 to 0.44)</td><td align="left">87</td><td align="left">0.22 (0.05 to 0.43)*</td><td align="left">88</td></tr>
<tr><td align="left">Days ISI above own 95th percentile</td><td align="left">Days</td><td align="left">0.18 (0.06 to 0.48)</td><td align="left">81</td><td align="left">0.18 (0.05 to 0.45)</td><td align="left">82</td><td align="left">0.19 (0.03 to 0.47)</td><td align="left">78</td></tr>
</tbody>
</table>

**Table 4.** Province slope differences between series, 1991 to 2025. Difference, Theil-Sen slope a season of the difference between two series, averaged over stations; 95% CI, 95% confidence interval; q, false discovery rate within the twelve metrics of each contrast; version, FWI1987 to FWI2025 on the 13:00 observation; input, 13:00 observation to hourly weather under FWI2025; net, FWI1987 on the 13:00 observation to FWI2025 on hourly weather; BUI, Buildup Index; DC, Drought Code; DMC, Duff Moisture Code; FFMC, Fine Fuel Moisture Code; FWI, Fire Weather Index; ISI, Initial Spread Index.

<table>
<thead>
<tr><th colspan="2" align="center"></th><th colspan="2" align="center">Version</th><th colspan="2" align="center">Input</th><th colspan="2" align="center">Net</th></tr>
<tr><th width="2000" align="left">Metric</th><th width="220" align="left">Unit</th><th width="284" align="left">Difference (95% CI)</th><th width="228" align="left">q</th><th width="288" align="left">Difference (95% CI)</th><th width="220" align="left">q</th><th width="288" align="left">Difference (95% CI)</th><th width="220" align="left">q</th></tr>
</thead>
<tbody>
<tr><td align="left">Mean FWI</td><td align="left">Index</td><td align="left">0.02 (0.01 to 0.03)</td><td align="left">0.018</td><td align="left">−0.03 (−0.05 to −0.01)</td><td align="left">0.028</td><td align="left">−0.01 (−0.02 to 0.00)</td><td align="left">0.32</td></tr>
<tr><td align="left">Summed Daily Severity Rating</td><td align="left">Index</td><td align="left">2.38 (1.46 to 3.37)</td><td align="left">&lt; 0.001</td><td align="left">−2.71 (−4.28 to −1.35)</td><td align="left">0.002</td><td align="left">−0.35 (−1.04 to 0.33)</td><td align="left">0.37</td></tr>
<tr><td align="left">Peak BUI</td><td align="left">Index</td><td align="left">0.17 (0.03 to 0.27)</td><td align="left">0.036</td><td align="left">−0.05 (−0.14 to 0.05)</td><td align="left">0.61</td><td align="left">0.09 (−0.04 to 0.22)</td><td align="left">0.37</td></tr>
<tr><td align="left">Mean ISI</td><td align="left">Index</td><td align="left">0.01 (0.00 to 0.01)</td><td align="left">0.036</td><td align="left">0.00 (−0.01 to 0.01)</td><td align="left">0.63</td><td align="left">0.00 (0.00 to 0.01)</td><td align="left">0.54</td></tr>
<tr><td align="left">Mean DMC</td><td align="left">Index</td><td align="left">0.03 (0.00 to 0.06)</td><td align="left">0.099</td><td align="left">−0.09 (−0.14 to −0.05)</td><td align="left">0.002</td><td align="left">−0.07 (−0.11 to −0.03)</td><td align="left">0.010</td></tr>
<tr><td align="left">Peak DC</td><td align="left">Index</td><td align="left">0.17 (−0.04 to 0.37)</td><td align="left">0.12</td><td align="left">−0.03 (−0.17 to 0.11)</td><td align="left">0.70</td><td align="left">0.15 (−0.08 to 0.39)</td><td align="left">0.39</td></tr>
<tr><td align="left">Days above FFMC 91</td><td align="left">Days</td><td align="left">0.03 (0.00 to 0.07)</td><td align="left">0.11</td><td align="left">−0.04 (−0.16 to 0.04)</td><td align="left">0.61</td><td align="left">−0.03 (−0.10 to 0.03)</td><td align="left">0.54</td></tr>
<tr><td align="left">Days above FWI 19</td><td align="left">Days</td><td align="left">0.10 (0.03 to 0.17)</td><td align="left">0.019</td><td align="left">−0.22 (−0.31 to −0.12)</td><td align="left">0.002</td><td align="left">−0.11 (−0.16 to −0.05)</td><td align="left">0.010</td></tr>
<tr><td align="left">Days above FWI 30</td><td align="left">Days</td><td align="left">0.09 (0.05 to 0.15)</td><td align="left">0.003</td><td align="left">−0.14 (−0.22 to −0.08)</td><td align="left">0.002</td><td align="left">−0.05 (−0.08 to −0.02)</td><td align="left">0.010</td></tr>
<tr><td align="left">Days FWI above own 90th percentile</td><td align="left">Days</td><td align="left">−0.03 (−0.05 to 0.00)</td><td align="left">0.099</td><td align="left">−0.01 (−0.06 to 0.03)</td><td align="left">0.70</td><td align="left">−0.04 (−0.08 to −0.01)</td><td align="left">0.053</td></tr>
<tr><td align="left">Days FWI above own 95th percentile</td><td align="left">Days</td><td align="left">−0.01 (−0.03 to 0.01)</td><td align="left">0.44</td><td align="left">−0.01 (−0.04 to 0.03)</td><td align="left">0.70</td><td align="left">−0.01 (−0.05 to 0.01)</td><td align="left">0.47</td></tr>
<tr><td align="left">Days ISI above own 95th percentile</td><td align="left">Days</td><td align="left">−0.01 (−0.03 to 0.01)</td><td align="left">0.40</td><td align="left">0.01 (−0.04 to 0.04)</td><td align="left">0.70</td><td align="left">−0.02 (−0.05 to 0.01)</td><td align="left">0.39</td></tr>
</tbody>
</table>

**Table 5.** Detectable trends by metric, 1991 to 2025. Observed, median Theil-Sen slope a season over the stations and the three series; detectable, median minimum detectable trend a season at 90% power; below detectable, share of station trends smaller than their own detectable trend; BUI, Buildup Index; DC, Drought Code; DMC, Duff Moisture Code; FFMC, Fine Fuel Moisture Code; FWI, Fire Weather Index; ISI, Initial Spread Index.

<table>
<thead>
<tr><th width="2000" align="left">Metric</th><th width="256" align="left">Observed slope</th><th width="264" align="left">Detectable trend</th><th width="280" align="left">Below detectable (%)</th></tr>
</thead>
<tbody>
<tr><td align="left">Mean FWI</td><td align="left">0.17</td><td align="left">0.36</td><td align="left">93.2</td></tr>
<tr><td align="left">Summed Daily Severity Rating</td><td align="left">9.89</td><td align="left">25.48</td><td align="left">95.1</td></tr>
<tr><td align="left">Peak BUI</td><td align="left">1.26</td><td align="left">4.16</td><td align="left">97.9</td></tr>
<tr><td align="left">Mean ISI</td><td align="left">0.04</td><td align="left">0.10</td><td align="left">88.1</td></tr>
<tr><td align="left">Mean DMC</td><td align="left">0.49</td><td align="left">1.44</td><td align="left">97.2</td></tr>
<tr><td align="left">Peak DC</td><td align="left">2.94</td><td align="left">11.84</td><td align="left">99.8</td></tr>
<tr><td align="left">Days above FFMC 91</td><td align="left">0.63</td><td align="left">1.18</td><td align="left">91.0</td></tr>
<tr><td align="left">Days above FWI 19</td><td align="left">0.75</td><td align="left">1.72</td><td align="left">93.7</td></tr>
<tr><td align="left">Days above FWI 30</td><td align="left">0.26</td><td align="left">1.15</td><td align="left">97.7</td></tr>
<tr><td align="left">Days FWI above own 90th percentile</td><td align="left">0.47</td><td align="left">1.40</td><td align="left">97.0</td></tr>
<tr><td align="left">Days FWI above own 95th percentile</td><td align="left">0.22</td><td align="left">1.00</td><td align="left">99.3</td></tr>
<tr><td align="left">Days ISI above own 95th percentile</td><td align="left">0.18</td><td align="left">0.63</td><td align="left">95.3</td></tr>
</tbody>
</table>

