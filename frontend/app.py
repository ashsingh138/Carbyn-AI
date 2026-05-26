import streamlit as st
import requests

from components.sidebar import render_sidebar
from components.image_viewer import show_uploaded_image
from components.response_card import render_response
from components.voice_input import voice_recorder

from ui_pages.upload_page import render_upload_section
from ui_pages.diagnostics_page import render_query_box
from ui_pages.chat_page import (
    render_chat_history,
    add_to_history
)


# Backend URL
BACKEND_URL = "http://127.0.0.1:8000"


# Page config
st.set_page_config(
    page_title="Carbyn AI Assistant",
    page_icon="🤖",
    layout="wide"
)


# Load CSS
with open("assets/styles.css") as f:

    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )


# Sidebar
render_sidebar()


# Main Title
st.title("🔧 AI Equipment Troubleshooting Assistant")

st.markdown("""
Analyze industrial equipment using:
- Vision AI
- Voice AI
- Retrieval-Augmented Generation (RAG)
""")


# Upload section
uploaded_file = render_upload_section()


# Voice recorder
audio_file = voice_recorder()


# Query box
query = render_query_box()


# Analyze button
if st.button("🚀 Analyze Equipment"):

    with st.spinner(
        "Analyzing equipment..."
    ):

        try:

            # ---------------------------------
            # Voice Transcription
            # ---------------------------------
            if audio_file is not None:

                audio_bytes = audio_file.read()

                audio_files = {
                    "file": (
                        "recorded_audio.wav",
                        audio_bytes,
                        "audio/wav"
                    )
                }

                speech_response = requests.post(
                    f"{BACKEND_URL}/speech/transcribe",
                    files=audio_files
                )

                if speech_response.status_code == 200:

                    query = speech_response.json()[
                        "transcription"
                    ]

                    # Display transcription
                    st.markdown(
                        f"""
                        <div style="
                            background-color:#1E3A5F;
                            padding:15px;
                            border-radius:10px;
                            margin-top:10px;
                            margin-bottom:15px;
                            color:white;
                            font-size:18px;
                        ">
                        <b>🎤 Transcribed Query:</b>
                        <br><br>
                        {query}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    # Validate transcription
                    if len(query.strip()) < 5:

                        st.error(
                            "Voice transcription too short. Please speak more clearly."
                        )

                        st.stop()

                else:

                    st.error(
                        "Speech transcription failed."
                    )

                    st.stop()

            # ---------------------------------
            # Validate Query
            # ---------------------------------
            if not query:

                st.warning(
                    "Please enter or record a query."
                )

                st.stop()

            # ---------------------------------
            # TEXT-ONLY / VOICE-ONLY MODE
            # ---------------------------------
            if uploaded_file is None:

                response = requests.post(
                    f"{BACKEND_URL}/assistant/query",
                    json={
                        "query": query
                    }
                )

                if response.status_code == 200:

                    result = response.json()

                    render_response(
                        result["response"]
                    )

                    add_to_history(
                        query,
                        result["response"]
                    )

                else:

                    st.error(
                        f"Backend Error: {response.text}"
                    )

            # ---------------------------------
            # MULTIMODAL MODE
            # ---------------------------------
            else:

                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        uploaded_file.type
                    )
                }

                data = {
                    "query": query
                }

                response = requests.post(
                    f"{BACKEND_URL}/multimodal/analyze-equipment",
                    files=files,
                    data=data
                )

                if response.status_code == 200:

                    result = response.json()

                    # Show uploaded image
                    show_uploaded_image(
                        uploaded_file
                    )

                    # Show AI response
                    render_response(
                        result["analysis"]
                    )

                    # Save history
                    add_to_history(
                        query,
                        result["analysis"]
                    )

                else:

                    st.error(
                        f"Backend Error: {response.text}"
                    )

        except Exception as e:

            st.error(
                f"Error: {str(e)}"
            )


# Divider
st.markdown("---")


# Chat History
st.subheader(
    "💬 Previous Diagnostics"
)

render_chat_history()