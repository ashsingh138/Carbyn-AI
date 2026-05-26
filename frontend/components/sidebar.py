import streamlit as st


def render_sidebar():

    st.sidebar.title("⚙️ Carbyn AI")

    st.sidebar.markdown("""
    ## Industrial Assistant

    ### Features
    - Vision AI
    - Voice AI
    - RAG Retrieval
    - Equipment Diagnostics
    - Troubleshooting Guidance

    ---
    
    ### Supported Equipment
    - Circuit Breakers
    - Electrical Panels
    - Industrial Control Systems
    - HVAC Components
    """)

    st.sidebar.success("System Online")