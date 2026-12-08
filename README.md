# U.S. Adult Obesity and Physical Inactivity Analysis (2011–2016)

Exploratory SQL, Python, Excel, and Looker Studio analysis of U.S. Adult Obesity and Physical Inactivity trends using CDC Behavioral Risk Factor Surveillance System (BRFSS) data (2011–2016).

![Dashboard Preview](reports/dashboard.PNG)

## About the Project
The goal of this analysis was to track how adult obesity (`Q036`) and physical inactivity (`Q047`) changed across 54 U.S. states and territories over six years, identify which states had the highest rates, and examine how both indicators vary by household income and education.

- **Dataset:** CDC Nutrition, Physical Activity, and Obesity - BRFSS (2011–2016), covering 47,338 cleaned state-level records (representing 2,661,894 cumulative survey observations for overall adult obesity totals).
- **Tools:** Python (`pandas`, `matplotlib`, `seaborn`, `scipy`), SQLite, Microsoft Excel, and Looker Studio.
- **Live Dashboard:** [View Interactive Looker Studio Dashboard](https://datastudio.google.com/reporting/12d4cde0-dccc-45d2-8718-698fd7c5477a)

## Main Findings
- **Adult obesity increased steadily:** Across all 54 states and territories, the unweighted average for adult obesity rose every year from 27.59% in 2011 to 29.83% in 2016 (+2.24 percentage points), with a six-year average of 28.75%.
- **Physical inactivity alternated by year:** Mean physical inactivity averaged 24.73% overall, moving between higher odd years (around 25.7% to 26.3%) and lower even years (around 22.9% to 23.9%) because certain survey modules are asked every second year.
- **Highest rates were concentrated in the South and Appalachia:** Looking at the six-year average adult obesity rate (2011–2016) puts Mississippi (35.50%), West Virginia (35.05%), Louisiana (34.63%), Arkansas (34.35%), and Alabama (33.70%) at the top. In 2016 (the latest year in the study), these same five states led the country: West Virginia (37.7%), Mississippi (37.3%), Alabama (35.7%), Arkansas (35.7%), and Louisiana (35.5%).
- **Rates dropped consistently as income and education increased:** Across the six-year period, adults in households earning less than $15,000 had the highest average rates for both obesity (33.74%) and physical inactivity (36.47%), while adults in households earning $75,000 or more had the lowest rates (25.27% obesity and 14.22% inactivity). In 2016 alone, the income gap in obesity reached 7.81 percentage points (34.38% vs. 26.57%, p < 0.001), with obesity rates also dropping steadily from adults without a high school diploma down to college graduates.

## Project Brief (Phase 1: Ask)
- **Stakeholder:** Director of Chronic Disease Prevention and Community Wellness at a national public health agency.
- **Business Question:** How did adult obesity (`Q036`) and physical inactivity (`Q047`) change across U.S. states and socioeconomic groups between 2011 and 2016, and where should preventive health grant funding go first?
- **Decision Informed:** Deciding which states and lower-income communities should receive priority funding for annual community fitness and nutrition grants.
- **Analytical Questions:**
  1. How did mean adult obesity (`Q036`) and physical inactivity (`Q047`) change year-over-year from 2011 to 2016?
  2. How wide is the prevalence gap between adult obesity and physical inactivity, and did that gap widen between 2011 and 2016?
  3. How strongly does state-level physical inactivity correlate with adult obesity prevalence?
  4. How do adult obesity and physical inactivity rates differ across household income and education brackets?
  5. Which states recorded the highest six-year average rates of adult obesity?
- **Success Criteria:** Set up a reproducible cleaning, SQL, and Python workflow with logged quality checks, test key patterns for statistical significance (p < 0.05), identify the top 5 states by six-year average adult obesity prevalence, and compare obesity rates across household income and education brackets to guide preventive health grant funding.

## Project Files
```text
plp-capstone-c-louisa-mkhabela/
├── data/
│   ├── cdc_obesity.csv                                                     # Raw CDC BRFSS dataset (before cleaning)
│   └── clean_state_health.csv                                              # Cleaned BRFSS dataset (47,338 rows; public_health.db built locally)
├── notebooks/
│   ├── 01_cleaning.ipynb                                                   # Data auditing, cleaning, and SQLite export
│   ├── 02_eda.ipynb                                                        # Exploratory data analysis and charts
│   ├── 03_analysis.ipynb                                                   # Statistical testing and segmentation
│   └── US_adult_obesity_inactivity_analysis.ipynb                          # Full end-to-end exploratory analysis
├── reports/
│   ├── figures/                                                            # Saved exploratory and segmentation charts
│   ├── U.S. Adult Obesity & Physical Inactivity Analysis Presentation.pdf  # Stakeholder presentation deck
│   ├── dashboard.PNG                                                       # Looker Studio dashboard screenshot
│   ├── executive_summary.md                                                # One-page stakeholder summary
│   └── obesity_inactivity_summary.xlsx                                     # Multi-tab Excel summary workbook
├── sql/
│   └── queries.sql                                                         # Analytical SQL queries
├── src/
│   └── cleaning.py                                                         # Reusable data cleaning script
├── README.md
└── requirements.txt
