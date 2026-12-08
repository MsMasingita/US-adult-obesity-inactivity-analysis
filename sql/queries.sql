-- Query 1: Indicator coverage across states and territories (uses INNER JOIN)
SELECT
    i.question_id,
    i.health_class,
    i.question,
    COUNT(*) AS total_records,
    COUNT(DISTINCT m.state_abbr) AS geographic_areas_covered
FROM state_health_metrics m
INNER JOIN survey_indicators i
    ON m.question_id = i.question_id
GROUP BY i.question_id, i.health_class, i.question
ORDER BY i.health_class, i.question_id;


-- Query 2: Annual unweighted state/territory average obesity trend with year-over-year change (uses LAG window function)
SELECT
    year,
    ROUND(AVG(prevalence_pct), 2) AS avg_obesity_pct,
    ROUND(
        AVG(prevalence_pct) - LAG(AVG(prevalence_pct)) OVER (ORDER BY year),
        2
    ) AS yoy_change_pp
FROM state_health_metrics
WHERE question_id = 'Q036'
  AND strat_category = 'Total'
GROUP BY year
ORDER BY year;


-- Query 3: Geographic areas exceeding 33% adult obesity in 2016 (uses GROUP BY with HAVING)
SELECT
    state_name,
    state_abbr,
    ROUND(AVG(prevalence_pct), 1) AS obesity_pct,
    SUM(sample_size) AS total_respondents
FROM state_health_metrics
WHERE question_id = 'Q036'
  AND year = 2016
  AND strat_category = 'Total'
GROUP BY state_name, state_abbr
HAVING AVG(prevalence_pct) >= 33.0
ORDER BY obesity_pct DESC;


-- Query 4: 2016 adult obesity rank across all states and territories (uses RANK window function)
SELECT
    RANK() OVER (ORDER BY prevalence_pct DESC) AS national_rank,
    state_name,
    state_abbr,
    ROUND(prevalence_pct, 1) AS obesity_pct,
    ROUND(low_ci, 1) AS low_95_ci,
    ROUND(high_ci, 1) AS high_95_ci
FROM state_health_metrics
WHERE question_id = 'Q036'
  AND year = 2016
  AND strat_category = 'Total'
ORDER BY national_rank;


-- Query 5: 2016 adult obesity by household income bracket (uses GROUP BY)
SELECT
    strat_group AS income_bracket,
    ROUND(AVG(prevalence_pct), 2) AS avg_obesity_pct,
    ROUND(MIN(prevalence_pct), 1) AS lowest_geographic_area_pct,
    ROUND(MAX(prevalence_pct), 1) AS highest_geographic_area_pct,
    COUNT(DISTINCT state_abbr) AS geographic_areas_reporting
FROM state_health_metrics
WHERE question_id = 'Q036'
  AND year = 2016
  AND strat_category = 'Income'
GROUP BY strat_group
ORDER BY avg_obesity_pct DESC;
