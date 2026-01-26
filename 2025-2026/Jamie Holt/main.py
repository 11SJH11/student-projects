import streamlit as st
from ui.load_data import render_load_data
from ui.model_selection import render_model_selection
from ui.parameter_config import render_parameter_config
from ui.training_execution import render_training_execution
from ui.performance_evaluation import render_performance_evaluation
from ui.experiment_tracking import render_experiment_tracking
from ui.styles import inject_global_styles

st.set_page_config(page_title="Anomaly Detection Prototype", layout="wide")
inject_global_styles()



# ---- session state (shared app data) ----
if "dataset" not in st.session_state:
    st.session_state.dataset = None
if "dataset_name" not in st.session_state:
    st.session_state.dataset_name = None
if "dataset_filtered" not in st.session_state:
    st.session_state.dataset_filtered = None


PAGES = {
    "Load Data": render_load_data,
    "Model Selection": render_model_selection,
    "Parameter Configuration": render_parameter_config,
    "Training Execution": render_training_execution,
    "Performance Evaluation": render_performance_evaluation,
    "Experiment Tracking": render_experiment_tracking,
}

with st.sidebar:
    st.title("Anomaly Detection UI")
    page = st.radio("Workflow", list(PAGES.keys()))

PAGES[page]()