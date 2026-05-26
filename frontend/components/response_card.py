import streamlit as st


def render_response(response_text):

    st.markdown(
        f"""
        <div class="response-card">
        <h3>🤖 AI Analysis</h3>
        <p>{response_text}</p>
        </div>
        """,
        unsafe_allow_html=True
    )