import streamlit as st

def header_home():

    logo_url="https://i.ibb.co/4r5X1FY/apnacollege.png"
    st.markdown("""
    <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-botton-30px">
    <img src=`{logo_url}` height:100px;  />
    <h1 style='text-align:center; color:#E0E3FF'>SWAP<br/>Class</h1>
    </div>
""", unsafe_allow_html=True)