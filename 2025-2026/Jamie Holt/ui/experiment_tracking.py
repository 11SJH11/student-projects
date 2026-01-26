# ui/experiment_tracking_ui.py
import streamlit as st
import pandas as pd

def render_experiment_tracking():
    st.header("Experiment Tracking (MLflow)")
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.dataframe(pd.DataFrame({"RunID":["run_1","run_2"],"Model":["LSTM","Autoencoder"],"RMSE":[0.1,0.08],"F1":[0.7,0.75]}))
    st.markdown('</div>', unsafe_allow_html=True)
    st.button("Open MLflow Interface")
    st.write("[ Placeholder values ]")