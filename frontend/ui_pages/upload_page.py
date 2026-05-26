import streamlit as st


def render_upload_section():

    st.markdown(
        """
        <div class="upload-box">
        <h3>📤 Upload Equipment Image</h3>
        </div>
        """,
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Choose Equipment Image",
        type=["png", "jpg", "jpeg"]
    )

    return uploaded_file