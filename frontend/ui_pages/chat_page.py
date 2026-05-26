import streamlit as st


def render_chat_history():

    if "history" not in st.session_state:
        st.session_state.history = []

    for item in st.session_state.history:

        st.markdown(
            f"""
            <div class="chat-box">
            <b>Question:</b><br>
            {item['query']}
            <br><br>
            <b>Response:</b><br>
            {item['response']}
            </div>
            """,
            unsafe_allow_html=True
        )


def add_to_history(query, response):

    st.session_state.history.append({
        "query": query,
        "response": response
    })