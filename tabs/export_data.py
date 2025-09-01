import streamlit as st
import pandas as pd
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def export_data_tab(df_filtered, demand_stats, new_demand, optimal_inventory):
    st.subheader("📑 Export Reports")

    # --- Excel Export ---
    output = BytesIO()
    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        # Export key dataframes
        df_filtered.to_excel(writer, sheet_name="Raw Data", index=False)
        demand_stats.to_excel(writer, sheet_name="Inventory Optimization", index=False)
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