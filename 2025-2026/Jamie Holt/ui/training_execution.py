# ui/training_execution_ui.py
import streamlit as st

def render_training_execution():
    st.header("Training Execution")
    col1, col2 = st.columns([2,1])
    with col1:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.radio("Mode", ["Prediction","Anomaly Detection"], horizontal=True)
        st.selectbox("Anomaly Type", ["Reconstruction Error","Price Spike","Volatility Change"])
        st.progress(30)
        st.write("Training status: Running | Epoch 1/50 | Time elapsed: 00:32")
        st.button("Start Training")
        st.button("Stop Training")
        st.markdown('</div>', unsafe_allow_html=True)
        
    """with col2:
        st.markdown('<div class="panel console">', unsafe_allow_html=True)
        st.write("Console output will appear here…")
        st.markdown('</div>', unsafe_allow_html=True)"""