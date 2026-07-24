import streamlit as st

st.title("login form ")

name = st.text_input("Enter your name", "Type here...")

emial = st.text_input("Enter your email", "Type here...")




if st.button("Submit"):
    result = name.title()  
    st.success(result)


