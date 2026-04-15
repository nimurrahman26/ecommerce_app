import streamlit as st
import pandas as pd

st.title("💰 Checkout")

cart = st.session_state.cart

if cart:
    df = pd.DataFrame(cart)

    df = df.groupby("item", as_index=False).agg({
        "price": "first",
        "qty": "sum"
    })

    df["total"] = df["price"] * df["qty"]

    st.dataframe(df)

    total = df["total"].sum()

    st.write("### Total Amount:", total)

    if st.button("Confirm Order"):
        st.success("✅ Order placed!")
        st.session_state.cart = []
else:
    st.info("No items to checkout")