# ui/performance_evaluation_ui.py
import streamlit as st

def render_performance_evaluation():
    st.header("Performance Evaluation")
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.write("[ Predicted vs Actual Chart Placeholder ]")
    st.write("[ Reconstruction Error Chart Placeholder ]")
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="panel metrics">', unsafe_allow_html=True)
    for m in ["RMSE","MAE","Accuracy","F1"]:
        st.markdown(f'<div class="metric"><h3>{m}</h3><p>0.00</p></div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    st.button("Export CSV")
    st.button("Export Chart")
    st.button("Export Metrics")