import streamlit as st
from prophet import Prophet ## Facebook Prophet Library

## Prophet is easier and works great for business data like sales & demand.
## It handles seasonality, holidays, and missing data automatically.
## You can also add regressors to account for external factors.

def demand_forecast_tab(df_filtered):
    st.subheader("🔮 Demand Forecasting")

    # Prepare data for Prophet
    df_forecast = df_filtered.groupby("Date")["Demand"].sum().reset_index()
    df_forecast = df_forecast.rename(columns={"Date": "ds", "Demand": "y"})

    # Fit Prophet model
    model = Prophet(yearly_seasonality=True, daily_seasonality=False)
    model.fit(df_forecast)

    # Future dataframe (next 90 days)
    future = model.make_future_dataframe(periods=90)
    forecast = model.predict(future)

    # Plot forecast
    st.subheader("📈 Forecast for Next 90 Days")
    fig1 = model.plot(forecast)
    st.pyplot(fig1)

    # Plot forecast components (trend + seasonality)
    st.subheader("📊 Trend & Seasonality")
    fig2 = model.plot_components(forecast)
    st.pyplot(fig2)

    # Show forecasted values in a table
    st.subheader("📋 Forecasted Demand Table")
    st.dataframe(forecast[["ds", "yhat", "yhat_lower", "yhat_upper"]].tail(15))