import streamlit as st


def show_uploaded_image(image):

    st.image(
        image,
        caption="Uploaded Equipment Image",
        use_container_width=True
    )