import streamlit as st

def insights_tab():
    # Load and display correlation heatmap
    st.subheader("Correlation Heatmap")
    st.image("tabs/images/insight_heatmap.png", caption="Full Correlation Heatmap", use_column_width=True)

    st.markdown("""
    ## 🔎 Key Insights from the Correlation Heatmap

    ### 1. Strongest Correlations with **Demand**
    - **Units Sold → Demand (0.83):** Very strong and expected — the more units sold, the higher the demand.
    - **Units Ordered → Demand (0.51):** Moderate relationship — demand is partly met by orders, but not perfectly (possible stockouts/cancellations).
    - **Discount → Demand (0.22):** Small but positive — discounts boost demand slightly, but not the main driver.
    - **Inventory Level → Demand (0.13):** Very weak — stocking more items doesn’t necessarily increase demand.

    ---

    ### 2. Relationships Among Independent Variables
    - **Units Ordered ↔ Units Sold (0.43):** More orders usually mean more sales, but not 1:1 due to constraints.
    - **Price ↔ Discount (-0.09):** Slight negative correlation — higher discounts reduce effective price.
    - **Product ID ↔ Price (0.31):** Certain products consistently priced higher.
    - **Category ↔ Price (-0.41):** Stronger negative correlation — some categories are much cheaper/expensive than others.

    ---

    ### 3. Weak or No Correlation
    - **Weather Condition & Seasonality → Demand:** Very weak correlations. Either external conditions have little impact here, or they’re too broadly encoded.
    - **Region & Store ID → Demand:** Weak relationships — demand patterns aren’t just explained by geography or store identity.

    ---

    ### 4. Practical Business Implications
    ✅ Use **Units Sold and Units Ordered** as primary predictors for demand.  
    ✅ **Discounts help**, but only moderately — apply strategically.  
    ✅ **Inventory planning** should rely on forecasts, not just stock levels.  
    ✅ Pay attention to **category–price dynamics** — pricing strategy differs across categories.  
    """)

