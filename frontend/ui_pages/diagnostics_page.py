import streamlit as st


def render_query_box():

    query = st.text_input(
        "🔍 Ask Diagnostic Question",
        placeholder="Why is this breaker overheating?"
    )

    return query