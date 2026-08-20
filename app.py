import streamlit as st

st.set_page_config(page_title="Hello, Steve!", page_icon="👋", layout="centered")

st.markdown(
    """
    <h1 style='text-align: center; color: #FF4B4B;'>
        👋 Hello, My Name is Steve.
    </h1>
    <p style='text-align: center; color: gray; font-size: 1.1rem;'>
        Welcome to my first Streamlit app!
    </p>
    
    <p style='text-align: center; color: gray; font-size: 1.1rem;'>
        This is my first Day using Streamlit
    </p>
    """,
    unsafe_allow_html=True,
)
