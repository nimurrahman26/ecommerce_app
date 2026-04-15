import streamlit as st
import pandas as pd

st.title("🛍 Products")

data = {
    "item": ["Pen", "Book", "Bag"],
    "price": [10, 50, 100]
}

df = pd.DataFrame(data)

st.dataframe(df)

item = st.selectbox("Select item", df["item"])
qty = st.number_input("Quantity", min_value=1, value=1)

if st.button("Add to Cart"):
    selected = df[df["item"] == item].iloc[0]

    st.session_state.cart.append({
        "item": selected["item"],
        "price": selected["price"],
        "qty": qty
    })

    st.success(f"{item} added ({qty})")