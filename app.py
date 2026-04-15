import streamlit as st

st.title("🛒 My E-Commerce App")

st.write("Use sidebar to navigate")

if "cart" not in st.session_state:
    st.session_state.cart = []