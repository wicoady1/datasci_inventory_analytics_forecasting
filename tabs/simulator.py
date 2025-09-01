import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import xlsxwriter
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
    
def simulator_tab(df_filtered):
    st.subheader("🧪 What-if Scenario Simulator")

    # User inputs
    discount_change = st.slider("Change Discount (%)", -50, 50, 0)
    new_lead_time = st.slider("Change Lead Time (days)", 1, 30, 7)

    # Assume elasticity
    elasticity = -1.2
    st.markdown(f"**Assumed Price Elasticity of Demand**: {elasticity}")

    # Base demand
    base_demand = df_filtered["Demand"].mean()

    # Adjust demand for discount effect
    demand_multiplier = (1 + (discount_change/100) * elasticity)
    new_demand = base_demand * demand_multiplier

    # Demand variability
    demand_std = df_filtered["Demand"].std()

    # Safety Stock & Inventory
    Z = 1.65  # 95% service level
    safety_stock = Z * demand_std * np.sqrt(new_lead_time)
    optimal_inventory = new_demand * new_lead_time + safety_stock

    # Results
    st.markdown(f"""
    ### 📊 Scenario Results
    - **Discount Change:** {discount_change}%
    - **New Lead Time:** {new_lead_time} days  
    - **Adjusted Avg Demand:** {new_demand:.2f} units/day  
    - **Safety Stock:** {safety_stock:.2f} units  
    - **Optimal Inventory:** {optimal_inventory:.2f} units  
    """)

    # Visualization
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(["Base Demand", "Adjusted Demand"], [base_demand, new_demand], color=["gray", "blue"])
    ax.set_ylabel("Units per Day")
    st.pyplot(fig)

    # Export Results
    # --- Excel Export ---
    output = BytesIO()
    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        # Export key dataframes
        df_filtered.to_excel(writer, sheet_name="Raw Data", index=False)
        
        # Create a DataFrame for inventory optimization data
        optimization_data = pd.DataFrame({
            'Metric': ['Base Demand', 'Adjusted Demand', 'Safety Stock', 'Optimal Inventory', 'Lead Time'],
            'Value': [base_demand, new_demand, safety_stock, optimal_inventory, new_lead_time]
        })
        optimization_data.to_excel(writer, sheet_name="Inventory Optimization", index=False)
    excel_data = output.getvalue()

    st.download_button(
        label="⬇️ Download Excel Report",
        data=excel_data,
        file_name="inventory_report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    # --- PDF Export ---
    pdf_buffer = BytesIO()
    c = canvas.Canvas(pdf_buffer, pagesize=letter)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, 750, "Inventory Report")
    c.setFont("Helvetica", 12)
    c.drawString(50, 720, f"Total Records: {len(df_filtered)}")
    c.drawString(50, 700, f"Avg Daily Demand: {df_filtered['Demand'].mean():.2f}")
    c.drawString(50, 680, f"Forecasted Demand (Next Period): {new_demand:.2f}")
    c.drawString(50, 660, f"Optimal Inventory Level: {optimal_inventory:.2f}")
    c.drawString(50, 640, f"Service Level: 95%")
    c.save()

    st.download_button(
        label="⬇️ Download PDF Summary",
        data=pdf_buffer.getvalue(),
        file_name="inventory_summary.pdf",
        mime="application/pdf"
    )
