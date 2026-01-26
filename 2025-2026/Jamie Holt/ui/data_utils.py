# ui/data_utils.py
from __future__ import annotations

import pandas as pd


def infer_datetime_column(df: pd.DataFrame) -> str | None:
    if df is None or df.empty:
        return None

    common = ["date", "datetime", "timestamp", "time", "ds"]
    for c in df.columns:
        if str(c).strip().lower() in common:
            return c

    for c in df.columns:
        if pd.api.types.is_datetime64_any_dtype(df[c]):
            return c

    for c in df.columns:
        if pd.api.types.is_object_dtype(df[c]) or pd.api.types.is_string_dtype(df[c]):
            try:
                parsed = pd.to_datetime(df[c], errors="coerce")
                if parsed.notna().mean() > 0.8:
                    return c
            except Exception:
                pass

    return None


def infer_asset_column(df: pd.DataFrame) -> str | None:
    if df is None or df.empty:
        return None

    candidates = ["asset", "symbol", "ticker", "coin", "crypto", "pair"]
    for c in df.columns:
        if str(c).strip().lower() in candidates:
            return c

    for c in df.columns:
        if pd.api.types.is_object_dtype(df[c]) or pd.api.types.is_string_dtype(df[c]):
            nunique = df[c].nunique(dropna=True)
            if 2 <= nunique <= 50:
                sample = df[c].dropna().astype(str).head(50)
                if sample.str.len().median() <= 6:
                    return c

    return None


def numeric_feature_columns(df: pd.DataFrame, datetime_col: str | None = None) -> list[str]:
    if df is None or df.empty:
        return []

    cols = df.select_dtypes(include="number").columns.tolist()
    if datetime_col and datetime_col in cols:
        cols.remove(datetime_col)
    return cols
