import streamlit as st
import matplotlib.pyplot as plt

def overview_tab(df_filtered):
    st.line_chart(df_filtered.groupby("Date")[["Inventory Level", "Units Sold", "Demand"]].mean())

    st.subheader("📈 Demand Over Time")
    fig, ax = plt.subplots(figsize=(10, 4))
    df_filtered.groupby("Date")["Demand"].sum().plot(ax=ax)
    plt.title("Demand Trend")
    st.pyplot(fig)

    st.subheader("📊 Demand by Category")
    fig, ax = plt.subplots(figsize=(8, 4))
    st.bar_chart(df_filtered.groupby("Category")["Demand"].sum())
    ## sns.barplot(x="Category", y="Demand", data=df_filtered, estimator=sum, ax=ax)
    plt.xticks(rotation=45)
    ## st.pyplot(fig)

    st.subheader("🏬 Demand by Region")
    fig, ax = plt.subplots(figsize=(8, 4))
    st.bar_chart(df_filtered.groupby("Region")["Demand"].sum())
    ## sns.barplot(x="Region", y="Demand", data=df_filtered, estimator=sum, ax=ax)
    plt.xticks(rotation=45)
    ## st.pyplot(fig)