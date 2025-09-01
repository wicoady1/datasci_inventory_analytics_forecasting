import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def inventory_optimization_tab(df_filtered):
    st.subheader("📦 Optimal Inventory Suggestions")

    # Choose granularity (per Category or Product)
    option = st.radio("Optimize by:", ["Category", "Product ID"])

    if option == "Category":
        group_field = "Category"
    else:
        group_field = "Product ID"

    # Aggregate demand
    demand_stats = df_filtered.groupby(group_field)["Demand"].agg(
        avg_demand="mean",
        std_demand="std"
    ).reset_index()

    # Assume lead time (days)
    lead_time = st.slider("Assumed Lead Time (days)", 1, 30, 7)

    # Service level (Z-score)
    service_level = st.selectbox("Service Level (Z-score)", [1.28, 1.65, 2.05], index=1)
    service_dict = {1.28: "90%", 1.65: "95%", 2.05: "98%"}

    # Compute Safety Stock & Optimal Inventory
    demand_stats["Safety Stock"] = service_level * demand_stats["std_demand"] * np.sqrt(lead_time)
    demand_stats["Optimal Inventory"] = demand_stats["avg_demand"] * lead_time + demand_stats["Safety Stock"]

    st.markdown(f"**Assumptions:** Lead Time = {lead_time} days, Service Level = {service_dict[service_level]}")

    # Show table
    st.dataframe(demand_stats.round(2))

    # Bar chart visualization
    st.subheader("📊 Optimal Inventory Levels")
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(x=group_field, y="Optimal Inventory", data=demand_stats, ax=ax)
    plt.xticks(rotation=45)
    st.pyplot(fig)