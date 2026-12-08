# Dataset Documentation and Privacy Statement

## Data Source and Licence
- **Dataset:** Nutrition, Physical Activity, and Obesity - Behavioral Risk Factor Surveillance System (BRFSS)
- **Publisher:** Centers for Disease Control and Prevention (CDC), National Center for Chronic Disease Prevention and Health Promotion
- **Source URL:** https://data.cdc.gov/Nutrition-Physical-Activity-and-Obesity/Nutrition-Physical-Activity-and-Obesity-Behavioral/hn4x-zwk7
- **Licence:** Public Domain (as identified in the CDC dataset metadata)
- **Date Accessed:** November 2026
- **Coverage:** Survey years 2011 to 2016 across 54 U.S. states and territories (`47,338` cleaned rows across 9 nutrition, physical activity, and obesity indicators)

## Table Grain and Fields Used
- **Grain:** Each row represents one state-level or territory-level prevalence estimate for a specific `year`, `state_abbr`, `question_id`, `strat_category`, and `strat_group`.
- **Aggregation Note:** Because `strat_category` separates estimates for the total population and demographic subgroups (`Total`, `Gender`, `Age (years)`, `Education`, `Income`, and `Race/Ethnicity`), state and yearly summaries of overall prevalence must filter to `strat_category = 'Total'` to avoid mixing overall estimates with subgroup estimates.
- **Columns in `data/clean_state_health.csv`:**
  - `year` (integer): Survey year (2011 to 2016)
  - `state_abbr` (string): Two-letter U.S. state or territory code
  - `state_name` (string): Full U.S. state or territory name
  - `health_class` (string): Broad health category (`Obesity / Weight Status`, `Physical Activity`, `Fruits and Vegetables`)
  - `question_id` (string): CDC indicator code (`Q036` for adult obesity and `Q047` for physical inactivity)
  - `question` (string): Full BRFSS survey question text
  - `strat_category` (string): Demographic grouping dimension (`Total`, `Gender`, `Age (years)`, `Education`, `Income`, `Race/Ethnicity`)
  - `strat_group` (string): Specific subgroup label within `strat_category`
  - `prevalence_pct` (float): Estimated percentage of adults meeting the indicator (`Data_Value`)
  - `low_ci` (float): Lower 95% confidence interval bound
  - `high_ci` (float): Upper 95% confidence interval bound
  - `sample_size` (integer): Number of survey respondents in that group

## Raw Data and Reproducibility
- To rerun the cleaning script from the raw CDC export, download the CSV from the CDC Data Portal link above and save it as `data/cdc_obesity.csv` before running `notebooks/01_cleaning.ipynb`.
- Run `notebooks/01_cleaning.ipynb` first. It generates the cleaned CSV files and creates `data/public_health.db`, including the `state_health_metrics` table. Notebooks `02_eda.ipynb` and `03_analysis.ipynb` then use this SQLite database and should be run after notebook 01.

## Ethics and Privacy Statement
- **Personal and Sensitive Fields:** The BRFSS public dataset includes demographic breakdown fields (`Gender`, `Age (years)`, `Race/Ethnicity`, `Income`, and `Education`) along with state and territory names (`state_abbr`, `state_name`). It does not contain any direct personally identifiable information (PII) such as names, phone numbers, street addresses, ID numbers, or individual respondent IDs.
- **Removed or Excluded Fields:** The cleaning process retained 12 core analytical columns and excluded the remaining raw metadata fields, including footnote codes and map-related fields. Rows with missing prevalence values (`Data_Value`) or sample sizes (`Sample_Size`) were excluded.
- **How Published Outputs Protect Individual Privacy:** The cleaned dataset contains aggregated state- and territory-level prevalence estimates, demographic subgroup estimates, confidence intervals, and sample sizes. It does not contain individual-level survey responses or direct personal identifiers. Published outputs report aggregate statistics rather than information about identifiable respondents.
