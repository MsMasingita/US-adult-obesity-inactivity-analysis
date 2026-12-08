import pandas as pd

KEEP_COLUMNS = [
    "YearStart",
    "LocationAbbr",
    "LocationDesc",
    "Class",
    "QuestionID",
    "Question",
    "StratificationCategory1",
    "Stratification1",
    "Data_Value",
    "Low_Confidence_Limit",
    "High_Confidence_Limit",
    "Sample_Size",
]


def load_raw_data(filepath):
    """Load the entire raw CSV file (all 33 columns)."""
    return pd.read_csv(filepath)


def clean_data(df_raw):
    """Audit, prune empty metadata, clean rows, and return (clean_df, national_df, cleaning_log)."""
    cleaning_log = []
    df = df_raw.copy()
    cleaning_log.append(f"Loaded full raw dataset: {len(df):,} rows and {df.shape[1]} columns.")

    df.columns = df.columns.str.strip()

    dropped_cols = df.shape[1] - len(KEEP_COLUMNS)
    df = df[KEEP_COLUMNS].copy()
    cleaning_log.append(
        f"Dropped {dropped_cols} empty or redundant metadata columns; kept {df.shape[1]} core columns."
    )

    text_cols = [
        "LocationAbbr",
        "LocationDesc",
        "Class",
        "QuestionID",
        "Question",
        "StratificationCategory1",
        "Stratification1",
    ]
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip()
    cleaning_log.append("Stripped leading and trailing spaces from text fields.")

    df["YearStart"] = pd.to_numeric(df["YearStart"], errors="coerce").astype("Int64")
    num_cols = ["Data_Value", "Low_Confidence_Limit", "High_Confidence_Limit", "Sample_Size"]
    for col in num_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    dups = df.duplicated().sum()
    df = df.drop_duplicates().copy()
    cleaning_log.append(f"Checked duplicates: removed {dups} duplicate rows.")

    missing_before = df[["Data_Value", "Sample_Size"]].isna().any(axis=1).sum()
    df = df.dropna(subset=["Data_Value", "Sample_Size"]).copy()
    df["Sample_Size"] = df["Sample_Size"].astype(int)
    cleaning_log.append(
        f"Dropped {missing_before:,} rows with missing Data_Value or Sample_Size."
    )

    invalid_pct = ((df["Data_Value"] < 0) | (df["Data_Value"] > 100)).sum()
    df = df[(df["Data_Value"] >= 0) & (df["Data_Value"] <= 100)].copy()
    cleaning_log.append(f"Validated Data_Value range (0-100%): removed {invalid_pct} invalid rows.")

    df = df.rename(
        columns={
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
    )

    national_df = df[df["state_abbr"] == "US"].copy()
    clean_df = df[df["state_abbr"] != "US"].copy()
    cleaning_log.append(
        f"Separated {len(national_df):,} national ('US') benchmark rows from "
        f"{len(clean_df):,} state/territory rows."
    )

    return clean_df, national_df, cleaning_log


def split_tables(clean_df):
    """Split cleaned data into two related tables for our SQLite database."""
    survey_indicators = (
        clean_df[["question_id", "health_class", "question"]]
        .drop_duplicates()
        .sort_values("question_id")
        .reset_index(drop=True)
    )

    state_health_metrics = clean_df[
        [
            "year",
            "state_abbr",
            "state_name",
            "question_id",
            "strat_category",
            "strat_group",
            "prevalence_pct",
            "low_ci",
            "high_ci",
            "sample_size",
        ]
    ].reset_index(drop=True)

    return survey_indicators, state_health_metrics
