
import pandas as pd


def get_column_type(series):

    if pd.api.types.is_numeric_dtype(series):
        return "numeric"

    if pd.api.types.is_datetime64_any_dtype(series):
        return "datetime"

    if series.nunique() < 20:
        return "categorical"

    return "text"

def numeric_profile(series):

    return {
        "min": float(series.min()),
        "max": float(series.max()),
        "mean": float(series.mean()),
        "median": float(series.median()),
        "missing": int(series.isna().sum())
    }

def categorical_profile(series):

    return {
        "unique_values": int(series.nunique()),
        "top_values": series.value_counts().head(5).to_dict(),
        "missing": int(series.isna().sum())
    }
def detect_semantic(column_name):

    column_name = column_name.lower()

    if "date" in column_name or "time" in column_name:
        return "time"

    if "sales" in column_name or "revenue" in column_name:
        return "metric"

    if "region" in column_name or "country" in column_name:
        return "geography"

    return "unknown"



def get_csv_metadata(file_path):

    df = pd.read_csv(file_path)

    schema = {}

    for col in df.columns:

        series = df[col]

        dtype = get_column_type(series)

        if dtype == "numeric":
            stats = numeric_profile(series)
        else:
            stats = categorical_profile(series)

        schema[col] = {
            "dtype": dtype,
            "stats": stats,
            "semantic": detect_semantic(col)
        }

    dataset_info = {
        "rows": len(df),
        "columns": schema,
        "samples": df.head(5).to_dict(orient="records")
    }

    return dataset_info


