# Inventory Analytics Dashboard

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

A comprehensive inventory analytics and forecasting dashboard built with Streamlit. This application helps businesses analyze inventory data, forecast demand, optimize inventory levels, and run what-if scenarios for better inventory management decisions.

## 🌟 Features

- **📊 Interactive Dashboard**: Filter data by date range, region, and product category
- **📈 Overview**: Visualize inventory trends, demand patterns by category and region
- **🔍 Correlation Insights**: Understand relationships between variables with heatmaps
- **🔮 Demand Forecasting**: Predict future demand using Facebook Prophet
- **📦 Inventory Optimization**: Calculate optimal inventory levels and safety stock
- **🧪 What-if Simulator**: Test scenarios with different discount rates and lead times
- **📑 Export Reports**: Download analysis results as Excel or PDF

## 📋 Project Structure

```
├── dataset/                  # Data files
│   ├── sales_data.csv        # Original sales data
│   └── sales_data_encoded.csv # Encoded categorical data
├── main.py                   # Main Streamlit application
├── preanalysis_script/       # Data analysis scripts
│   ├── 1_data_check_cleaning.py
│   ├── 2_categorical_to_numeric.py
│   ├── 2a_categorical_analysis.py
│   └── 2b_heatmap_visualization.py
├── tabs/                     # Dashboard tab components
│   ├── __init__.py
│   ├── demand_forecast.py
│   ├── export_data.py
│   ├── images/               # Images for the dashboard
│   ├── insight.py
│   ├── inventory_optimization.py
│   ├── overview.py
│   └── simulator.py
└── requirements.txt          # Project dependencies
```

## 🚀 Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/data_inventory_analytics_forecast.git
   cd data_inventory_analytics_forecast
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 📊 Usage

1. Run the Streamlit application:
   ```bash
   streamlit run main.py
   ```

2. Open your browser and navigate to the URL shown in the terminal (typically http://localhost:8501)

3. Use the sidebar filters to select date ranges, regions, and product categories

4. Navigate through the tabs to explore different analyses and visualizations

## 📝 Data Preparation

Before running the dashboard, you can use the pre-analysis scripts to prepare and explore your data:

1. Data check and cleaning:
   ```bash
   python preanalysis_script/1_data_check_cleaning.py
   ```

2. Convert categorical variables to numeric for correlation analysis:
   ```bash
   python preanalysis_script/2_categorical_to_numeric.py
   ```

3. Perform categorical analysis:
   ```bash
   python preanalysis_script/2a_categorical_analysis.py
   ```

4. Generate heatmap visualizations:
   ```bash
   python preanalysis_script/2b_heatmap_visualization.py
   ```

## 📦 Dependencies

- streamlit
- pandas
- numpy
- matplotlib
- seaborn
- prophet
- scikit-learn
- xlsxwriter
- reportlab

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.