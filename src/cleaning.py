from pathlib import Path
import pandas as pd

CDC_COLUMNS = {
    "YearStart": "year",
    "LocationAbbr": "state_abbr",
    "LocationDesc": "state_name",
    "Class": "health_class",
    "QuestionID": "question_id",
    "Question": "question",
    "StratificationCategory1": "strat_category",
    "Stratification1": "strat_group",
    "Data_Value": "prevalence_pct",
    "Low_Confidence_Limit": "low_ci",
    "High_Confidence_Limit": "high_ci",
    "Sample_Size": "sample_size",
}

TEXT_COLS = [
    "state_abbr",
    "state_name",
    "health_class",
    "question_id",
    "question",
    "strat_category",
    "strat_group",
]

NUM_COLS = ["year", "prevalence_pct", "low_ci", "high_ci", "sample_size"]
GRAIN_COLS = ["year", "state_abbr", "question_id", "strat_category", "strat_group"]


def clean_brfss_data(df_raw: pd.DataFrame, year_min: int = 2011, year_max: int = 2016):
    df = df_raw.rename(columns={k: v for k, v in CDC_COLUMNS.items() if k in df_raw.columns}).copy()

    expected = list(CDC_COLUMNS.values())
    missing = [col for col in expected if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df = df[expected].copy()
    log = {"initial_rows": len(df), "steps": []}

    for col in TEXT_COLS:
        df[col] = df[col].astype(str).str.strip()

    for col in NUM_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    n_before = len(df)
    df = df[df["year"].between(year_min, year_max)].copy()
    log["steps"].append(f"Filtered to {year_min}-{year_max}: dropped {n_before - len(df)} rows.")

    # CDC suppresses prevalence estimates for small subgroup sample sizes
    n_before = len(df)
    df = df.dropna(subset=["prevalence_pct", "sample_size", "state_abbr", "question_id"]).copy()
    log["steps"].append(f"Removed {n_before - len(df)} CDC-suppressed rows missing prevalence or sample size.")

    # Exclude national 'US' summary rows so state-level averages are not skewed
    n_before = len(df)
    df = df[df["state_abbr"] != "US"].copy()
    if n_before != len(df):
        log["steps"].append(f"Excluded {n_before - len(df)} national 'US' aggregate rows.")

    n_before = len(df)
    df = df.drop_duplicates(subset=GRAIN_COLS).copy()
    log["steps"].append(f"Removed {n_before - len(df)} duplicate grain records.")

    df["year"] = df["year"].astype(int)
    df["sample_size"] = df["sample_size"].astype(int)
    df = df.sort_values(GRAIN_COLS).reset_index(drop=True)

    log["final_rows"] = len(df)
    log["rows_removed_total"] = log["initial_rows"] - log["final_rows"]
    return df, log


if __name__ == "__main__":
    default_csv = Path("data/clean_state_health.csv")
    if default_csv.exists():
        cleaned_df, audit_log = clean_brfss_data(pd.read_csv(default_csv))
        print(audit_log)
