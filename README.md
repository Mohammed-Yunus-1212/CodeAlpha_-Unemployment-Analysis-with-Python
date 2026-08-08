# CodeAlpha Unemployment Analysis with Python

An interactive data analytics & visualization dashboard built with **Streamlit**, **Pandas**, **Plotly**, and **Folium** to analyze unemployment trends in India before and during the COVID-19 pandemic (2019 - 2020).

## 📌 Project Overview
Unemployment is a critical economic indicator. This application explores dataset insights from Indian States & Union Territories across different zones (North, South, East, West, Northeast, Central) and areas (Urban vs Rural). It provides deep insights into the economic impact of COVID-19 lockdowns on employment rates, labor participation, and regional variations.

## 🚀 Key Features
- **Interactive Overview & KPI Metrics**: Visual summary of overall unemployment rate, total estimated labor force, and employed vs. unemployed counts.
- **Pre-COVID vs. COVID-19 Impact Analysis**: Direct comparative analysis evaluating how lockdowns (March 2020 - October 2020) affected employment rates across states.
- **Geographic Map Visualization**: Interactive map with Folium displaying state-wise unemployment rates and heatmaps.
- **Urban vs. Rural Comparison**: Breakdown of employment trends by geographic area.
- **State & Regional Deep Dive**: Detailed state-by-state filterable charts, trendlines, correlation heatmaps, and raw data export (CSV).

## 🛠️ Tech Stack & Dependencies
- **Python 3.9+**
- **Streamlit** - Web Application Framework
- **Pandas & NumPy** - Data Cleaning, Transformation & Analytics
- **Plotly Express / Graph Objects** - Interactive Visualizations
- **Folium & Streamlit-Folium** - Geospatial Mapping

## 📦 Installation & Setup

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/Mohammed-Yunus-1212/CodeAlpha_-Unemployment-Analysis-with-Python.git
   cd CodeAlpha_-Unemployment-Analysis-with-Python
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit App:**
   ```bash
   streamlit run app.py
   ```

## 📊 Dataset Information
- `Unemployment in India.csv`: Contains monthly state-level data segmented by Rural and Urban areas.
- `Unemployment_Rate_upto_11_2020.csv`: Contains state and regional zone dataset up to November 2020 with geographic coordinates.

---
*Created as part of the CodeAlpha Data Analytics Internship Task.*
