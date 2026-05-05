import streamlit as st
import pandas as pd

st.title("Pricing Simulator (Basic Version)")

# ===== INPUT =====

st.header("1. Business Info")

price = st.number_input("Current Price", value=100.0)
cost = st.number_input("Cost per unit", value=60.0)
quantity = st.number_input("Current Quantity", value=1000)

st.header("2. Market Assumptions (Range)")

ind_min, ind_max = st.slider("Industry Growth (%)", 0.0, 20.0, (3.0, 8.0))
inf_min, inf_max = st.slider("Inflation (%)", 0.0, 20.0, (2.0, 6.0))
inc_min, inc_max = st.slider("Income Growth (%)", 0.0, 20.0, (2.0, 5.0))
ela_min, ela_max = st.slider("Price Elasticity", 0.0, 3.0, (1.2, 1.8))

st.header("3. Simulation Setting")

max_increase = st.slider("Max Price Increase (%)", 0, 30, 20)
step = st.slider("Step (%)", 1, 10, 5)

# ===== BUTTON =====

if st.button("Run Simulation"):

    # ===== LẤY GIÁ TRỊ TRUNG BÌNH =====
    industry = (ind_min + ind_max) / 2 / 100
    inflation = (inf_min + inf_max) / 2 / 100
    income = (inc_min + inc_max) / 2 / 100
    elasticity = (ela_min + ela_max) / 2

    results = []

    for p in range(0, max_increase + 1, step):

        increase = p / 100

        # Giá mới
        new_price = price * (1 + increase)

        # Volume change
        volume_change = industry + income - elasticity * increase

        new_quantity = quantity * (1 + volume_change)

        # Cost mới
        new_cost = cost * (1 + inflation)

        # Profit
        profit = (new_price - new_cost) * new_quantity

        results.append({
            "Price Increase (%)": p,
            "Profit": profit
        })

    df = pd.DataFrame(results)

    # ===== OUTPUT =====
    st.subheader("Results Table")
    st.dataframe(df)

    st.subheader("Chart")
    st.line_chart(df.set_index("Price Increase (%)"))

    # ===== TÌM OPTIMAL =====
    best = df.loc[df["Profit"].idxmax()]

    st.success(f"Optimal price increase: {best['Price Increase (%)']}%")
    st.write(f"Expected Profit: {int(best['Profit'])}")