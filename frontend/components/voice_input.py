import streamlit as st


def voice_recorder():

    audio_value = st.audio_input(
        "🎤 Speak Your Diagnostic Query"
    )

    return audio_value