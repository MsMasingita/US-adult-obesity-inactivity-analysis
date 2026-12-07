# U.S. Adult Obesity, Physical Inactivity, and Income Disparities (2011–2016)

## Background
To see which states and demographic groups carry the highest adult obesity burden—and which daily habits track closest with it—I analyzed 47,338 cleaned state-level records from the CDC Behavioral Risk Factor Surveillance System (BRFSS). The dataset covers 54 U.S. states and territories between 2011 and 2016.

## Main Findings
- **Adult obesity rose every year between 2011 and 2016.** Across states and territories, average adult obesity prevalence climbed steadily from 27.59% in 2011 to 29.83% in 2016 (+2.24 percentage points), without a single year showing a drop.
- **High prevalence is concentrated in the South and Appalachia.** In 2016, the highest adult obesity rates appeared in West Virginia (37.7%), Mississippi (37.3%), Alabama (35.7%), Arkansas (35.7%), and Louisiana (35.5%).
- **Physical inactivity tracks closely with state obesity rates.** Comparing 2016 state totals shows a strong positive correlation between adults reporting no leisure-time physical activity (`Q047`) and adult obesity (`Q036`), with a p-value well below 0.001.
- **Obesity rates drop steadily as household income rises.** In 2016, adults earning under $15,000 per year had an average obesity rate of 34.38%, compared to 26.57% among adults earning $75,000 or more—a 7.81 percentage-point gap confirmed via Welch's t-test (p < 0.001).

## Practical Recommendations
1. Direct community physical activity funding and safe public recreation spaces toward high-burden states (especially West Virginia, Mississippi, Alabama, Arkansas, and Louisiana) and lower-income neighborhoods where household income sits below $25,000.
2. Pair local physical activity programs with affordable fresh-food access initiatives rather than treating exercise or diet separately.

## Limitations
- BRFSS relies on self-reported height, weight, and physical activity from telephone surveys, which usually underestimates true clinical obesity rates.
- Because the records are state-level averages rather than individual patient records, correlations show population-level patterns rather than direct individual causation.
