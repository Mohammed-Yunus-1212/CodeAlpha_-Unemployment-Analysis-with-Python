import streamlit as st
import pandas as pd
import numpy as np
import datetime

# Import data loader
from data_loader import load_and_clean_data

# Optional imports for rich charts
try:
    import plotly.express as px
    import plotly.graph_objects as go
    HAS_PLOTLY = True
except ImportError:
    HAS_PLOTLY = False

try:
    import folium
    from streamlit_folium import st_folium
    HAS_FOLIUM = True
except ImportError:
    HAS_FOLIUM = False

try:
    from streamlit_option_menu import option_menu
    HAS_OPTION_MENU = True
except ImportError:
    HAS_OPTION_MENU = False

# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="India Unemployment Analysis & Policy Dashboard",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# Modern Dark Glassmorphism Design System (CSS Injection)
# ---------------------------------------------------------
st.markdown("""
<style>
    /* Global Styles & Dark Theme Base */
    .stApp {
        background-color: #0f172a;
        color: #f8fafc;
        font-family: 'Inter', system-ui, -apple-system, sans-serif;
    }

    /* Glassmorphic Container Cards */
    .glass-card {
        background: rgba(30, 41, 59, 0.7);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.5);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .glass-card:hover {
        border-color: rgba(56, 189, 248, 0.3);
        box-shadow: 0 15px 35px -5px rgba(56, 189, 248, 0.15);
    }

    /* Metric Cards */
    .metric-card {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.9), rgba(15, 23, 42, 0.9));
        border: 1px solid rgba(56, 189, 248, 0.2);
        border-radius: 14px;
        padding: 18px 20px;
        text-align: left;
        box-shadow: 0 4px 20px rgba(0,0,0,0.3);
    }
    .metric-label {
        font-size: 0.85rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #94a3b8;
        margin-bottom: 6px;
    }
    .metric-value {
        font-size: 1.85rem;
        font-weight: 700;
        color: #f8fafc;
        line-height: 1.2;
    }
    .metric-badge-red {
        display: inline-block;
        background: rgba(244, 63, 94, 0.2);
        color: #fb7185;
        border: 1px solid rgba(244, 63, 94, 0.3);
        padding: 3px 8px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-top: 6px;
    }
    .metric-badge-green {
        display: inline-block;
        background: rgba(16, 185, 129, 0.2);
        color: #34d399;
        border: 1px solid rgba(16, 185, 129, 0.3);
        padding: 3px 8px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-top: 6px;
    }
    .metric-badge-blue {
        display: inline-block;
        background: rgba(56, 189, 248, 0.2);
        color: #38bdf8;
        border: 1px solid rgba(56, 189, 248, 0.3);
        padding: 3px 8px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-top: 6px;
    }

    /* Headers & Title Styling */
    .app-title {
        background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.3rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        margin-bottom: 4px;
    }
    .app-subtitle {
        color: #94a3b8;
        font-size: 1.05rem;
        font-weight: 400;
        margin-bottom: 24px;
    }

    /* Policy Card Styling */
    .policy-box {
        background: rgba(30, 41, 59, 0.6);
        border-left: 4px solid #38bdf8;
        border-radius: 8px;
        padding: 16px 20px;
        margin-bottom: 16px;
    }
    .policy-title {
        color: #38bdf8;
        font-weight: 700;
        font-size: 1.1rem;
        margin-bottom: 6px;
    }
    .policy-text {
        color: #cbd5e1;
        font-size: 0.95rem;
        line-height: 1.5;
    }

    /* Custom Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #090d16 !important;
        border-right: 1px solid rgba(255, 255, 255, 0.08);
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Load Cached Data
# ---------------------------------------------------------
@st.cache_data
def get_data():
    return load_and_clean_data(".")

df_india, df_macro = get_data()

# ---------------------------------------------------------
# Sidebar Filters & Navigation
# ---------------------------------------------------------
with st.sidebar:
    st.markdown("<div style='text-align: center; padding-bottom: 10px;'><span style='font-size: 3rem;'>📉</span></div>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; color: #38bdf8; font-weight: 800; margin-top: -10px;'>Unemployment AI</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #64748b; font-size: 0.85rem;'>Python Analytics & Policy Suite</p>", unsafe_allow_html=True)
    st.divider()

    # Navigation menu
    if HAS_OPTION_MENU:
        selected_tab = option_menu(
            menu_title=None,
            options=[
                "Executive Overview",
                "COVID-19 Impact",
                "Rural vs Urban",
                "Geographic Patterns",
                "Seasonal Analytics",
                "Policy Simulator",
                "Data Explorer"
            ],
            icons=["speedometer2", "virus", "houses", "geo-alt", "graph-up-arrow", "lightbulb", "table"],
            default_index=0,
            styles={
                "container": {"padding": "0!important", "background-color": "transparent"},
                "icon": {"color": "#38bdf8", "font-size": "1rem"},
                "nav-link": {
                    "font-size": "0.9rem",
                    "text-align": "left",
                    "margin": "4px 0",
                    "padding": "10px 14px",
                    "border-radius": "8px",
                    "color": "#94a3b8"
                },
                "nav-link-selected": {"background-color": "rgba(56, 189, 248, 0.15)", "color": "#38bdf8", "font-weight": "600"}
            }
        )
    else:
        selected_tab = st.radio(
            "Select View",
            [
                "Executive Overview",
                "COVID-19 Impact",
                "Rural vs Urban",
                "Geographic Patterns",
                "Seasonal Analytics",
                "Policy Simulator",
                "Data Explorer"
            ]
        )

    st.divider()
    st.markdown("### 🎛️ Data Filters")

    # Dataset Source toggle
    dataset_choice = st.selectbox(
        "Dataset Source",
        ["Detailed Rural/Urban (2019-2020)", "Macro Regional with Coordinates (2020)"]
    )
    
    active_df = df_india if dataset_choice == "Detailed Rural/Urban (2019-2020)" else df_macro

    # Date range filter
    min_date = active_df['Date'].min().date()
    max_date = active_df['Date'].max().date()
    
    date_range = st.date_input(
        "Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_d, end_d = date_range
    else:
        start_d, end_d = min_date, max_date

    # State filter
    all_states = sorted(active_df['State'].unique().tolist())
    selected_states = st.multiselect(
        "Select States",
        options=all_states,
        default=all_states[:8]
    )
    if not selected_states:
        selected_states = all_states

    # Area filter (if available)
    if 'Area' in active_df.columns:
        selected_area = st.radio("Area Sector", ["All", "Rural", "Urban"], horizontal=True)
    else:
        selected_area = "All"

    # Zone filter
    zones = ["All"] + sorted([z for z in active_df['Zone'].dropna().unique().tolist() if z not in ['nan', 'Other']])
    selected_zone = st.selectbox("Geographic Zone", zones)

# ---------------------------------------------------------
# Filter Application
# ---------------------------------------------------------
filtered_df = active_df.copy()

# Date filter
filtered_df = filtered_df[(filtered_df['Date'].dt.date >= start_d) & (filtered_df['Date'].dt.date <= end_d)]

# State filter
filtered_df = filtered_df[filtered_df['State'].isin(selected_states)]

# Area filter
if selected_area != "All" and 'Area' in filtered_df.columns:
    filtered_df = filtered_df[filtered_df['Area'] == selected_area]

# Zone filter
if selected_zone != "All" and 'Zone' in filtered_df.columns:
    filtered_df = filtered_df[filtered_df['Zone'] == selected_zone]

# ---------------------------------------------------------
# Header Banner
# ---------------------------------------------------------
st.markdown("<h1 class='app-title'>🇮🇳 Unemployment Rate Analysis in India</h1>", unsafe_allow_html=True)
st.markdown("<p class='app-subtitle'>Exploratory Data Analysis, COVID-19 Impact Assessment & Data-Driven Economic Policy Insights</p>", unsafe_allow_html=True)

# ---------------------------------------------------------
# TAB 1: EXECUTIVE OVERVIEW
# ---------------------------------------------------------
if selected_tab == "Executive Overview":
    st.markdown("### 📊 National & Regional KPI Metrics")
    
    # Calculate key aggregate metrics
    avg_unemp = filtered_df['Unemployment_Rate'].mean()
    tot_employed = filtered_df['Employed'].sum() / 1e6  # in Millions
    tot_unemployed = filtered_df['Estimated_Unemployed'].sum() / 1e6 # in Millions
    avg_lpr = filtered_df['Labour_Participation_Rate'].mean()

    # Calculate Pre-COVID vs COVID comparison
    pre_covid_mean = filtered_df[filtered_df['Period'].str.contains('Pre-COVID')]['Unemployment_Rate'].mean()
    covid_mean = filtered_df[filtered_df['Period'].str.contains('COVID Impact')]['Unemployment_Rate'].mean()

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-label'>Avg Unemployment Rate</div>
            <div class='metric-value'>{avg_unemp:.2f}%</div>
            <span class='metric-badge-red'>COVID Peak: {filtered_df['Unemployment_Rate'].max():.1f}%</span>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-label'>Estimated Employed</div>
            <div class='metric-value'>{tot_employed:.1f} M</div>
            <span class='metric-badge-blue'>Active Workforce</span>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-label'>Estimated Unemployed</div>
            <div class='metric-value'>{tot_unemployed:.1f} M</div>
            <span class='metric-badge-red'>Job Seekers</span>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-label'>Labour Participation (LPR)</div>
            <div class='metric-value'>{avg_lpr:.2f}%</div>
            <span class='metric-badge-green'>Participation Ratio</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Main Trend Chart
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("#### 📈 National Unemployment Trend (May 2019 - Oct 2020)")
    
    ts_df = filtered_df.groupby('Date').agg({
        'Unemployment_Rate': 'mean',
        'Labour_Participation_Rate': 'mean',
        'Employed': 'sum'
    }).reset_index()

    if HAS_PLOTLY:
        fig_ts = px.line(
            ts_df, x='Date', y='Unemployment_Rate',
            title=None,
            markers=True,
            line_shape='spline',
            color_discrete_sequence=['#38bdf8']
        )
        fig_ts.add_vrect(
            x0="2020-03-25", x1="2020-05-31",
            annotation_text="Nationwide Lockdown Peak",
            annotation_position="top left",
            fillcolor="rgba(244, 63, 94, 0.2)", opacity=0.5,
            line_width=1, line_color="#fb7185"
        )
        fig_ts.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=20, r=20, t=20, b=20),
            yaxis_title="Unemployment Rate (%)",
            xaxis_title="Timeline",
            hovermode="x unified"
        )
        st.plotly_chart(fig_ts, use_container_width=True)
    else:
        st.line_chart(ts_df.set_index('Date')['Unemployment_Rate'])
    
    st.markdown("</div>", unsafe_allow_html=True)

    # Top 5 and Bottom 5 states
    col_left, col_right = st.columns(2)
    
    state_rank = filtered_df.groupby('State')['Unemployment_Rate'].mean().reset_index().sort_values('Unemployment_Rate', ascending=False)
    
    with col_left:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("#### 🚨 Top 5 States with Highest Unemployment Rate")
        top_5 = state_rank.head(5)
        if HAS_PLOTLY:
            fig_top = px.bar(
                top_5, x='Unemployment_Rate', y='State',
                orientation='h',
                color='Unemployment_Rate',
                color_continuous_scale=['#fb7185', '#e11d48'],
                text_auto='.1f'
            )
            fig_top.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                yaxis=dict(autorange="reversed"),
                coloraxis_showscale=False,
                margin=dict(l=10, r=10, t=10, b=10)
            )
            st.plotly_chart(fig_top, use_container_width=True)
        else:
            st.dataframe(top_5)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_right:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("#### ✅ Top 5 States with Lowest Unemployment Rate")
        bot_5 = state_rank.tail(5).sort_values('Unemployment_Rate', ascending=True)
        if HAS_PLOTLY:
            fig_bot = px.bar(
                bot_5, x='Unemployment_Rate', y='State',
                orientation='h',
                color='Unemployment_Rate',
                color_continuous_scale=['#059669', '#34d399'],
                text_auto='.1f'
            )
            fig_bot.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                yaxis=dict(autorange="reversed"),
                coloraxis_showscale=False,
                margin=dict(l=10, r=10, t=10, b=10)
            )
            st.plotly_chart(fig_bot, use_container_width=True)
        else:
            st.dataframe(bot_5)
        st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# TAB 2: COVID-19 IMPACT ANALYSIS
# ---------------------------------------------------------
elif selected_tab == "COVID-19 Impact":
    st.markdown("### 🦠 COVID-19 Lockdown Shock & Recovery Analysis")

    st.markdown("""
    <div class='glass-card' style='border-left: 4px solid #f43f5e;'>
        <h4 style='color: #fb7185; margin-bottom: 8px;'>⚠️ Key Finding: April-May 2020 Shockwave</h4>
        <p style='color: #cbd5e1;'>
            Following the nationwide COVID-19 lockdown announced in late March 2020, India witnessed an unprecedented surge in unemployment, peaking at over <b>23.5% nationally</b> in April-May 2020. Severe mobility restrictions crippled urban services and industrial hubs.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Pre-COVID vs COVID comparison by State
    period_df = filtered_df.groupby(['State', 'Period'])['Unemployment_Rate'].mean().reset_index()
    
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("#### 🔄 Pre-COVID vs. COVID Impact Period Comparison by State")
    
    if HAS_PLOTLY:
        fig_period = px.bar(
            period_df, x='State', y='Unemployment_Rate',
            color='Period',
            barmode='group',
            color_discrete_map={
                'Pre-COVID (May 2019 - Feb 2020)': '#38bdf8',
                'COVID Impact (Mar 2020 - Oct 2020)': '#f43f5e'
            }
        )
        fig_period.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis_tickangle=-45,
            yaxis_title="Mean Unemployment Rate (%)",
            margin=dict(l=20, r=20, t=30, b=80),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig_period, use_container_width=True)
    else:
        st.dataframe(period_df)
    st.markdown("</div>", unsafe_allow_html=True)

    # Max Peak Spike during Lockdown
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("#### ⛰️ Maximum Recorded Unemployment Rate Peak during COVID Lockdown")
    
    lockdown_peaks = filtered_df[filtered_df['Date'] >= '2020-03-01'].groupby('State').agg({
        'Unemployment_Rate': 'max'
    }).reset_index().sort_values('Unemployment_Rate', ascending=False)

    if HAS_PLOTLY:
        fig_peak = px.scatter(
            lockdown_peaks, x='State', y='Unemployment_Rate',
            size='Unemployment_Rate', color='Unemployment_Rate',
            color_continuous_scale='Reds',
            text='Unemployment_Rate'
        )
        fig_peak.update_traces(textposition='top center', texttemplate='%{text:.1f}%')
        fig_peak.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis_tickangle=-45,
            yaxis_title="Peak Unemployment Rate (%)",
            margin=dict(l=20, r=20, t=30, b=80)
        )
        st.plotly_chart(fig_peak, use_container_width=True)
    else:
        st.dataframe(lockdown_peaks)
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# TAB 3: RURAL VS URBAN DYNAMICS
# ---------------------------------------------------------
elif selected_tab == "Rural vs Urban":
    st.markdown("### 🏙️ Rural vs. Urban Employment Disparity")

    if 'Area' not in filtered_df.columns:
        st.info("Please switch Dataset Source in the sidebar to 'Detailed Rural/Urban (2019-2020)' to view Rural vs Urban breakdown.")
    else:
        col_ru1, col_ru2 = st.columns(2)

        with col_ru1:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("#### 📦 Distribution of Unemployment Rate: Rural vs Urban")
            if HAS_PLOTLY:
                fig_box = px.box(
                    filtered_df, x='Area', y='Unemployment_Rate',
                    color='Area',
                    points='all',
                    color_discrete_map={'Rural': '#34d399', 'Urban': '#818cf8'}
                )
                fig_box.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    yaxis_title="Unemployment Rate (%)",
                    showlegend=False
                )
                st.plotly_chart(fig_box, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

        with col_ru2:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("#### 📉 Labour Participation vs Unemployment Rate")
            if HAS_PLOTLY:
                fig_scatter = px.scatter(
                    filtered_df, x='Labour_Participation_Rate', y='Unemployment_Rate',
                    color='Area',
                    size='Employed',
                    hover_name='State',
                    color_discrete_map={'Rural': '#34d399', 'Urban': '#818cf8'}
                )
                fig_scatter.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    xaxis_title="Labour Participation Rate (%)",
                    yaxis_title="Unemployment Rate (%)"
                )
                st.plotly_chart(fig_scatter, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

        # Timeline comparison: Rural vs Urban over time
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("#### 🗓️ Rural vs Urban Unemployment Trend Timeline")
        ru_ts = filtered_df.groupby(['Date', 'Area'])['Unemployment_Rate'].mean().reset_index()
        
        if HAS_PLOTLY:
            fig_ru_ts = px.line(
                ru_ts, x='Date', y='Unemployment_Rate',
                color='Area',
                markers=True,
                color_discrete_map={'Rural': '#34d399', 'Urban': '#818cf8'}
            )
            fig_ru_ts.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                yaxis_title="Unemployment Rate (%)"
            )
            st.plotly_chart(fig_ru_ts, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# TAB 4: GEOGRAPHIC & REGIONAL PATTERNS
# ---------------------------------------------------------
elif selected_tab == "Geographic Patterns":
    st.markdown("### 🗺️ Geographic Distribution & Zone-wise Breakdown")

    # Map visualization centered specifically over India
    geo_df = filtered_df.dropna(subset=['Latitude', 'Longitude'])
    
    if not geo_df.empty:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("#### 📍 Interactive State Geographic Map of India")
        
        geo_agg = geo_df.groupby(['State', 'Latitude', 'Longitude', 'Zone']).agg({
            'Unemployment_Rate': 'mean',
            'Employed': 'mean'
        }).reset_index()

        map_style = st.radio("Map View Engine", ["Scatter Map (Plotly)", "Interactive OpenStreetMap (Folium)"], horizontal=True)

        if map_style == "Scatter Map (Plotly)" and HAS_PLOTLY:
            fig_map = px.scatter_geo(
                geo_agg,
                lat='Latitude',
                lon='Longitude',
                hover_name='State',
                hover_data={
                    'Latitude': ':.4f',
                    'Longitude': ':.4f',
                    'Unemployment_Rate': ':.2f%'
                },
                size='Unemployment_Rate',
                color='Unemployment_Rate',
                color_continuous_scale='Reds',
                projection="natural earth"
            )
            # Center precisely on India (Lat: 20.5937 N, Lon: 78.9629 E)
            fig_map.update_geos(
                center=dict(lat=22.5937, lon=78.9629),
                projection_scale=4.5,
                showcountries=True,
                countrycolor="#475569",
                showland=True,
                landcolor="#1e293b",
                showocean=True,
                oceancolor="#0f172a",
                lataxis=dict(range=[6, 37]),
                lonaxis=dict(range=[68, 97])
            )
            fig_map.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=0, r=0, t=0, b=0),
                height=500
            )
            st.plotly_chart(fig_map, use_container_width=True)

        elif HAS_FOLIUM:
            m = folium.Map(location=[22.5937, 78.9629], zoom_start=5, tiles="CartoDB dark_matter")
            for _, row in geo_agg.iterrows():
                radius = max(6, row['Unemployment_Rate'] * 1.2)
                folium.CircleMarker(
                    location=[row['Latitude'], row['Longitude']],
                    radius=radius,
                    popup=f"<b>{row['State']}</b><br>Unemployment Rate: {row['Unemployment_Rate']:.2f}%",
                    tooltip=f"{row['State']}: {row['Unemployment_Rate']:.2f}%",
                    color="#f43f5e",
                    fill=True,
                    fill_color="#fb7185",
                    fill_opacity=0.7
                ).add_to(m)
            st_folium(m, width=1100, height=500)
        else:
            st.dataframe(geo_agg[['State', 'Zone', 'Latitude', 'Longitude', 'Unemployment_Rate']])

        st.markdown("</div>", unsafe_allow_html=True)

    # Zone Analysis
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("#### 🧩 Zone-wise Unemployment Comparison (North, South, East, West, Northeast)")
    
    if 'Zone' in filtered_df.columns:
        zone_df = filtered_df[filtered_df['Zone'] != 'Other'].groupby('Zone').agg({
            'Unemployment_Rate': 'mean',
            'Labour_Participation_Rate': 'mean',
            'Employed': 'sum'
        }).reset_index().sort_values('Unemployment_Rate', ascending=False)

        if HAS_PLOTLY:
            fig_zone = px.pie(
                zone_df, names='Zone', values='Unemployment_Rate',
                hole=0.4,
                color_discrete_sequence=px.colors.qualitative.Pastel
            )
            fig_zone.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig_zone, use_container_width=True)
        else:
            st.dataframe(zone_df)
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# TAB 5: SEASONAL & TIME SERIES ANALYTICS
# ---------------------------------------------------------
elif selected_tab == "Seasonal Analytics":
    st.markdown("### 📈 Seasonal Trends & Heatmap Matrix")

    # Heatmap Matrix: States vs Year_Month
    pivot_df = filtered_df.pivot_table(
        index='State', columns='Year_Month', values='Unemployment_Rate', aggfunc='mean'
    ).fillna(0)

    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("#### 🌡️ Unemployment Rate Intensity Heatmap (States vs Timeline)")

    if HAS_PLOTLY:
        fig_heat = px.imshow(
            pivot_df,
            labels=dict(x="Year-Month", y="State", color="Unemployment Rate (%)"),
            x=pivot_df.columns,
            y=pivot_df.index,
            color_continuous_scale='magma',
            aspect="auto"
        )
        fig_heat.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            height=600
        )
        st.plotly_chart(fig_heat, use_container_width=True)
    else:
        st.dataframe(pivot_df)
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# TAB 6: POLICY INSIGHTS & SIMULATOR
# ---------------------------------------------------------
elif selected_tab == "Policy Simulator":
    st.markdown("### 💡 Data-Driven Economic & Social Policy Insights")

    st.markdown("""
    <div class='policy-box'>
        <div class='policy-title'>1. Rural Safety Net Expansion (MGNREGA Enhancement)</div>
        <div class='policy-text'>
            During the COVID shock, rural areas demonstrated stronger resilience due to agricultural absorption and MGNREGA wage support. Policy makers should expand guaranteed wage days from 100 to 150 days during economic distress periods.
        </div>
    </div>
    <div class='policy-box' style='border-left-color: #818cf8;'>
        <div class='policy-title' style='color: #818cf8;'>2. Urban Employment Guarantee Scheme (UEGS)</div>
        <div class='policy-text'>
            Urban informal workers suffered the highest unemployment spike (upwards of 45-75% in urban pockets like Puducherry, Bihar, Jharkhand). Implementing an Urban Employment Guarantee tailored for informal municipal services will stabilize urban distress.
        </div>
    </div>
    <div class='policy-box' style='border-left-color: #34d399;'>
        <div class='policy-title' style='color: #34d399;'>3. Targeted Credit & Payroll Subsidies for MSMEs</div>
        <div class='policy-text'>
            Micro, Small, and Medium Enterprises (MSMEs) account for the vast majority of non-farm employment. Targeted wage subsidies and low-interest liquidity bridges prevent mass worker layoffs during crises.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.markdown("### 🧮 Interactive Policy Impact Simulator")
    st.markdown("Estimate the potential reduction in national unemployment rate through strategic policy interventions:")

    col_sim1, col_sim2 = st.columns([1, 1])

    with col_sim1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        mgnrega_boost = st.slider("MGNREGA Budget Expansion (%)", 0, 50, 20, step=5)
        uegs_coverage = st.slider("Urban Employment Guarantee Adoption (%)", 0, 40, 15, step=5)
        msme_subsidy = st.slider("MSME Payroll Tax Credit (%)", 0, 30, 10, step=5)
        st.markdown("</div>", unsafe_allow_html=True)

    base_unemp = filtered_df['Unemployment_Rate'].mean()
    
    # Simple policy impact model
    reduction = (mgnrega_boost * 0.08) + (uegs_coverage * 0.12) + (msme_subsidy * 0.09)
    simulated_rate = max(1.5, base_unemp - reduction)
    jobs_saved_est = (reduction / 100.0) * (filtered_df['Employed'].sum() / 1e6)

    with col_sim2:
        st.markdown("<div class='glass-card' style='text-align: center;'>", unsafe_allow_html=True)
        st.markdown("#### Projected Simulation Results")
        st.markdown(f"<h2 style='color: #34d399; font-size: 2.8rem;'>{simulated_rate:.2f}%</h2>", unsafe_allow_html=True)
        st.markdown(f"<p style='color: #94a3b8;'>Estimated New Unemployment Rate (Down from <b>{base_unemp:.2f}%</b>)</p>", unsafe_allow_html=True)
        st.markdown(f"<div class='metric-badge-blue' style='font-size: 1rem; padding: 6px 14px;'>Estimated Jobs Preserved: <b>~{jobs_saved_est:.2f} Million</b></div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# TAB 7: DATA EXPLORER
# ---------------------------------------------------------
elif selected_tab == "Data Explorer":
    st.markdown("### 📁 Cleaned Data Explorer & Export")

    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("#### Filtered Dataset View")
    st.dataframe(filtered_df, use_container_width=True)
    
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Cleaned Dataset (CSV)",
        data=csv,
        file_name="cleaned_unemployment_data_india.csv",
        mime="text/csv"
    )
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.markdown("#### Statistical Summary")
    st.dataframe(filtered_df.describe().T, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.divider()
st.markdown("<div style='text-align: center; color: #64748b; font-size: 0.8rem;'>Built with Streamlit & Python | CodeAlpha Data Analytics Project</div>", unsafe_allow_html=True)
