import streamlit as st
import pandas as pd
from ui.data_utils import infer_datetime_column, infer_asset_column


def _load_uploaded_file(uploaded):
    if uploaded is None:
        return None

    name = uploaded.name.lower()
    try:
        if name.endswith(".csv"):
            return pd.read_csv(uploaded)
        if name.endswith(".xlsx") or name.endswith(".xls"):
            return pd.read_excel(uploaded)
    except Exception as e:
        st.error(f"Could not read file: {e}")
        return None


    st.error("Unsupported file type. Please upload a CSV or Excel file.")
    return None



def _apply_filters(df: pd.DataFrame, dt_col: str | None, asset_col: str | None,
                    date_range, interval: str, asset_value: str | None):
    if df is None or df.empty:
        return df

    out = df.copy()

    # Date filter
    if dt_col and date_range and len(date_range) == 2:
        try:
            out[dt_col] = pd.to_datetime(out[dt_col], errors="coerce")
            start, end = date_range
            start = pd.to_datetime(start)
            end = pd.to_datetime(end)
            out = out[(out[dt_col].notna()) & (out[dt_col] >= start) & (out[dt_col] <= end)]
        except Exception:
            pass

    # Asset filter
    if asset_col and asset_value and asset_value != "All":
        out = out[out[asset_col].astype(str) == str(asset_value)]

    if dt_col and interval and interval != "Raw":
        try:
            out = out.sort_values(dt_col)
            out = out.set_index(pd.to_datetime(out[dt_col], errors="coerce"))
            numeric = out.select_dtypes(include="number")
            non_numeric = out.drop(columns=numeric.columns, errors="ignore")
            numeric_rs = numeric.resample(interval).mean()
            non_numeric_rs = non_numeric.resample(interval).first() if not non_numeric.empty else None
            out = numeric_rs
            if non_numeric_rs is not None:
                out = out.join(non_numeric_rs, how="left")
            out = out.reset_index().rename(columns={out.columns[0]: dt_col})
        except Exception:
            pass

    return out

def render_load_data():
    st.header("Load Data")

    df = st.session_state.get("dataset")

    col1, col2, col3 = st.columns([2,2,1])
    
    # --- Data Sources ---
    with col1:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Data Sources")


        uploaded = st.file_uploader("Upload CSV / XLSX", type=["csv", "xlsx", "xls"], key="uploader")
        if uploaded is not None:
            loaded = _load_uploaded_file(uploaded)
            if loaded is not None:
                st.session_state.dataset = loaded
                st.session_state.dataset_name = uploaded.name
                st.session_state.dataset_filtered = None
                st.success(f"Loaded: {uploaded.name}")
                df = st.session_state.dataset


        st.caption("API buttons are placeholders in this prototype.")
        if st.button("Load API Data (Reddit)"):
            st.info("Prototype: connect Reddit loader later.")
        if st.button("Load API Data (NewsAPI)"):
            st.info("Prototype: connect NewsAPI loader later.")
    st.markdown('</div>', unsafe_allow_html=True)

    # --- Filters ---
    with col2:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Subset & Filters")
        if df is None or df.empty:
            st.info("Upload a dataset to enable filters.")
            date_range = None
            interval = "Raw"
            asset_value = None
        else:
            dt_col = infer_datetime_column(df)
            asset_col = infer_asset_column(df)


            # Date range
            if dt_col:
                try:
                    dt_series = pd.to_datetime(df[dt_col], errors="coerce")
                    min_d = dt_series.min()
                    max_d = dt_series.max()
                    if pd.notna(min_d) and pd.notna(max_d):
                        date_range = st.date_input(
                        f"Date range ({dt_col})",
                        value=(min_d.date(), max_d.date()),
                        key="date_range",
                        )
                    else:
                        date_range = None
                        st.caption(f"Could not infer valid dates from column '{dt_col}'.")
                except Exception:
                  date_range = None
            else:
                date_range = None
                st.caption("No datetime column detected — date filtering disabled.")


            interval = st.selectbox(
                "Time interval",
                ["Raw", "1min", "5min", "15min", "1H", "4H", "1D"],
                index=0,
                key="interval",
            )


            # Asset dropdown
            if asset_col:
                assets = ["All"] + sorted(df[asset_col].dropna().astype(str).unique().tolist())
                asset_value = st.selectbox(
                f"Cryptocurrency ({asset_col})",
                assets,
                index=0,
                key="asset",
                )
            else:
                asset_value = None
                st.caption("No asset/symbol column detected — asset filtering disabled.")

            # Apply
            if st.button("Apply Filters"):
                filtered = _apply_filters(df, dt_col, asset_col, date_range, interval, asset_value)
                st.session_state.dataset_filtered = filtered
                st.success("Filters applied.")

        st.markdown('</div>', unsafe_allow_html=True)


    # --- Metadata ---
    with col3:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Metadata")
        df_show = st.session_state.get("dataset_filtered")
        active_df = df_show if df_show is not None else df


        if active_df is None or active_df.empty:
            st.write("No dataset loaded.")
        else:
            st.write(f"**Dataset:** {st.session_state.get('dataset_name') or 'Uploaded data'}")
            st.write(f"**Rows:** {len(active_df):,}")
            st.write(f"**Columns:** {active_df.shape[1]}")
            st.write("**Dtypes:**")
            st.caption(", ".join([f"{c}: {str(active_df[c].dtype)}" for c in active_df.columns[:8]]) + (" …" if active_df.shape[1] > 8 else ""))


        st.markdown('</div>', unsafe_allow_html=True)

    # --- preview ---
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.subheader("Dataset Preview")


    df_show = st.session_state.get("dataset_filtered")
    active_df = df_show if df_show is not None else df


    if active_df is None or active_df.empty:
        st.info("Upload a dataset to preview it here.")
    else:
        st.dataframe(active_df.head(25), use_container_width=True)


    st.markdown('</div>', unsafe_allow_html=True)