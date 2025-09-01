import streamlit as st
import pandas as pd

# ======================
# Page Config
# ======================
st.set_page_config(page_title="Inventory Analytics Dashboard", layout="wide")

## ===============
## LOAD DATASET
## ===============
@st.cache_data
def load_data():
    df = pd.read_csv("dataset/sales_data.csv", parse_dates=["Date"])
    return df

df = load_data()


# ======================
# Sidebar Filters
# ======================
st.sidebar.header("Filters")
date_range = st.sidebar.date_input("Select Date Range", [df["Date"].min(), df["Date"].max()])
regions = st.sidebar.multiselect("Select Region(s)", options=df["Region"].unique(), default=df["Region"].unique())
categories = st.sidebar.multiselect("Select Category(s)", options=df["Category"].unique(), default=df["Category"].unique())

# Apply filters
df_filtered = df[
    (df["Date"] >= pd.to_datetime(date_range[0])) &
    (df["Date"] <= pd.to_datetime(date_range[1])) &
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories))
]

# ======================
# KPIs
# ======================
st.title("📦 Inventory Analytics Dashboard")

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Demand", f"{df_filtered['Demand'].sum():,}")
with col2:
    st.metric("Avg Inventory Level", f"{df_filtered['Inventory Level'].mean():.0f}")
with col3:
    st.metric("Avg Units Sold", f"{df_filtered['Units Sold'].mean():.0f}")
with col4:
    stockout_risk = (df_filtered['Inventory Level'] < df_filtered['Demand']).mean() * 100
    st.metric("Stock-out Risk (%)", f"{stockout_risk:.2f}%")

# ======================
# Tabs for Analysis
# ======================
from tabs.insight import insights_tab
from tabs.overview import overview_tab
from tabs.demand_forecast import demand_forecast_tab
from tabs.inventory_optimization import inventory_optimization_tab
from tabs.simulator import simulator_tab
tab_overview, tab_insight, tab_demand, tab_inventory, tab_simulator, tab_export = st.tabs(["📈 Overview", "📊 Correlation Insights", "🔮 Demand Forecasting", "📦 Optimal Inventory Suggestions", "🧪 What-if Simulator", "📑 Export Reports"])

with tab_insight:
    st.subheader("Correlation Insight")
    insights_tab()

with tab_overview:
    st.subheader("Sales & Inventory Trends")
    overview_tab(df_filtered)

with tab_demand:
    st.subheader("Demand Forecasting")
    demand_forecast_tab(df_filtered)

with tab_inventory:
    st.subheader("Optimal Inventory Suggestions")
    inventory_optimization_tab(df_filtered)

with tab_simulator:
    st.subheader("What-if Simulator")
    st.info("Simulate different scenarios to see how changes affect demand, inventory, and costs.")
    simulator_tab(df_filtered)
