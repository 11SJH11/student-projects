# ui/parameter_config_ui.py
import streamlit as st

def render_parameter_config():
    st.header("Parameter Configuration")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Training Hyperparameters")
        st.number_input("Learning Rate", value=0.0001, step=0.0001, format="%.4f")
        st.number_input("Batch Size", value=32)
        st.number_input("Epochs", value=50)
        st.selectbox("Optimizer", ["Adam","SGD","RMSprop"])
        st.slider("Train/Val Split", 50, 90, 80)
        st.markdown('</div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Model Hyperparameters")
        st.number_input("Sequence Length", value=60)
        st.number_input("Hidden Units", value=128)
        st.number_input("Layers", value=2)
        st.slider("Dropout", 0.0, 0.5, 0.2)
        st.markdown('</div>', unsafe_allow_html=True)
    st.button("Save Config")
    st.button("Load Config")