# ui/model_selection_ui.py
import streamlit as st
import pandas as pd
from ui.data_utils import infer_asset_column, infer_datetime_column

def _describe_dataset_for_model(df: pd.DataFrame):
    """Dataset-derived info useful for Model Selection UI."""
    if df is None or df.empty:
        return None

    dt_col = infer_datetime_column(df)
    asset_col = infer_asset_column(df)

    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    feature_cols = numeric_cols.copy()

    if dt_col in feature_cols:
        feature_cols.remove(dt_col)

    seq_len = st.session_state.get("sequence_length", 60)

    return {
        "rows": len(df),
        "cols": df.shape[1],
        "dt_col": dt_col,
        "asset_col": asset_col,
        "n_features": len(feature_cols),
        "feature_cols_preview": feature_cols[:12],
        "sequence_length": seq_len,
    }


def render_model_selection():
    st.header("Model Selection")

    # Prefer filtered view if present
    df_filtered = st.session_state.get("dataset_filtered")
    df_raw = st.session_state.get("dataset")
    df = df_filtered if df_filtered is not None else df_raw

    dataset_name = st.session_state.get("dataset_name")

    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown('<div class="panel">', unsafe_allow_html=True)

        model = st.selectbox(
            "Select Model",
            ["LSTM", "GRU", "CNN-LSTM", "Autoencoder", "Transformer"],
        )

        st.subheader("Model Overview")
        st.caption("Prototype content — replace with real model registry metadata later.")

        OVERVIEWS = {
            "LSTM": "Recurrent model for sequential patterns; strong baseline for time series.",
            "GRU": "Simpler recurrent variant; often faster to train than LSTM.",
            "CNN-LSTM": "Hybrid feature extraction + temporal modelling; useful for local patterns.",
            "Autoencoder": "Learns reconstruction; anomalies detected via reconstruction error.",
            "Transformer": "Attention-based sequence model; can capture long-range dependencies.",
        }

        st.write(f"**{model}**")
        st.write(OVERVIEWS.get(model, ""))

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Dataset → Model Input")

        if df is None or getattr(df, "empty", True):
            st.info("No dataset loaded yet. Go to **Load Data** to upload a dataset.")
        else:
            info = _describe_dataset_for_model(df)
            st.write(f"**Dataset:** {dataset_name or 'Uploaded data'}")
            st.write(f"**Rows (active view):** {info['rows']:,}")
            st.write(f"**Detected datetime column:** {info['dt_col'] or 'None detected'}")
            st.write(f"**Detected asset column:** {info['asset_col'] or 'None detected'}")
            st.write(f"**Numeric feature count:** {info['n_features']}")
            st.write(
                f"**Prototype input shape (per sample):** "
                f"({info['sequence_length']}, {info['n_features']})"
            )

            if info["feature_cols_preview"]:
                st.caption(
                    "Feature columns (preview): "
                    + ", ".join(info["feature_cols_preview"])
                    + (" …" if info["n_features"] > len(info["feature_cols_preview"]) else "")
                )
            else:
                st.caption("No numeric feature columns detected.")

        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Model Details")
        st.write("**Intended use case:**")
        st.write("Anomaly detection and/or prediction (depending on selected mode).")
        st.write("**Input requirements:**")
        st.write("Sequence length, feature set, and preprocessing assumptions.")
        st.write("**Strengths / limitations:**")
        st.write("High-level trade-offs for interpretability, training speed, and accuracy.")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Compare")
        st.checkbox("Compare Models (UI only)")
        st.checkbox("Compare Hyperparameters (UI only)")
        st.markdown("</div>", unsafe_allow_html=True)
