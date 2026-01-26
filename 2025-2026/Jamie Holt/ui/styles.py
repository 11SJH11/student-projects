# ui/styles.py
import streamlit as st



def inject_global_styles():
    st.markdown("""
    <style>
    /* Make the app feel more spacious and readable */
    .block-container {padding-top: 2rem; padding-bottom: 2rem; max-width: 1600px;}
    .panel {border:0; border-bottom:1px solid #2b2f36; border-radius:0; padding:22px 0 22px 0; background:transparent; margin-bottom:24px;}
    .panel h3, .panel h2, .panel h1 {margin-top:0;}
    .metrics {display:grid; grid-template-columns: repeat(4, 1fr); gap:16px;}
    .metric {border:1px solid #2b2f36; border-radius:10px; padding:18px; text-align:center; font-size:1.1rem;}
    .console {border:1px solid #2b2f36; border-radius:12px; padding:16px; height:320px; overflow:auto; background:#0b0d12;}
    /* Slightly reduce sidebar width to give content more space */
    section[data-testid="stSidebar"] {min-width: 220px;}
    </style>
    """, unsafe_allow_html=True)