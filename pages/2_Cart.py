import streamlit as st
import pandas as pd

st.title("🧺 Cart")

if "cart" not in st.session_state:
    st.session_state.cart = []

cart = st.session_state.cart

if cart:
    df = pd.DataFrame(cart)

    # group করে qty add
    df = df.groupby("item", as_index=False).agg({
        "price": "first",
        "qty": "sum"
    })

    df["total"] = df["price"] * df["qty"]

    st.dataframe(df)

    st.write("### Total:", df["total"].sum())

    # ❌ Remove item
    remove_item = st.selectbox("Remove Item", df["item"])

    if st.button("Remove"):
        st.session_state.cart = [
            item for item in cart if item["item"] != remove_item
        ]
        st.success("Item removed")

else:
    st.info("Cart is empty")