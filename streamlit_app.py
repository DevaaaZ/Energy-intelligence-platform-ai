import streamlit as st
from agents.data_agent import DataAgent
from agents.analysis_agent import AnalysisAgent
from agents.report_agent import ReportAgent
import pandas as pd
from datetime import datetime

# Page config
st.set_page_config(
    page_title='Energy Intelligence Platform',
    layout='wide',
    initial_sidebar_state='expanded',
    menu_items={'About': 'Agent-Based Energy Demand & Outage Analysis System'}
)

# Custom CSS
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .metric-card, .success-card, .warning-card, .info-card {
        padding: 20px; border-radius: 10px; color: white;
        margin: 10px 0; box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .metric-card { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }
    .success-card { background: linear-gradient(135deg, #10b981 0%, #059669 100%); }
    .warning-card { background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%); }
    .info-card { background-color: white; color: black; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }
    h1 { color: #1e3a8a; font-weight: 700; }
    .sidebar-icon { text-align: center; font-size: 48px; margin: 20px 0; }
    </style>
""", unsafe_allow_html=True)

# Initialize agents
@st.cache_resource
def init_agents():
    return DataAgent(), AnalysisAgent(), ReportAgent()

da, an, rp = init_agents()

# Load data
@st.cache_data
def load_data():
    return da.load_demand(), da.load_outages()

df_demand, df_outages = load_data()

# Header
st.markdown("""
    <div style='background: linear-gradient(90deg, #1e3a8a 0%, #3b82f6 100%);
                padding: 30px; border-radius: 10px; margin-bottom: 30px;'>
        <h1 style='color: white;'>⚡ Energy Intelligence Platform</h1>
        <p style='color: #e0e7ff;'>Real-time Energy Demand & Outage Analysis</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("<div class='sidebar-icon'>⚡</div>", unsafe_allow_html=True)
    st.markdown("### 🎛️ Control Panel")
    st.markdown("---")

    # Region filter
    st.markdown("**📍 Region Filter**")
    region = st.selectbox(
        'Select Region',
        options=['All Regions'] + sorted(df_demand['region'].unique().tolist()),
        label_visibility='collapsed'
    )

    # Analysis type
    st.markdown("---")
    st.markdown("**📊 Analysis Type**")
    query = st.radio(
        'Choose analysis',
        options=[
            '🔝 Peak Demand Analysis',
            '📈 Outage Summary',
            '📊 Demand Trends',
            '🗺️ Regional Overview',
            '📋 Raw Data Explorer'
        ],
        label_visibility='collapsed'
    )

    # Quick stats
    st.markdown("---")
    st.markdown("### 📌 Quick Stats")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Regions", len(df_demand['region'].unique()))
    with col2:
        st.metric("Outages", len(df_outages))
    st.markdown("---")
    st.markdown("**💡 Tips**")
    st.info("Select different regions to compare demand and outage insights.")

# ================================
# 🔝 Peak Demand Analysis
# ================================
if query == '🔝 Peak Demand Analysis':
    st.markdown(f"## 🔝 Peak Demand Analysis - {region}")

    filtered_demand = df_demand if region == 'All Regions' else df_demand[df_demand['region'] == region]

    if filtered_demand.empty:
        st.warning(f"No demand data available for region: {region}")
    else:
        peak = an.peak_demand(filtered_demand)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""
                <div class='info-card'>
                    <h3 style='color: #3b82f6;'>🔥 Peak Demand</h3>
                    <h2 style='color: #1e3a8a;'>{peak['demand_mw']:.2f} MW</h2>
                    <p>Maximum recorded</p>
                </div>
            """, unsafe_allow_html=True)
        with col2:
            avg_demand = filtered_demand['demand_mw'].mean()
            st.markdown(f"""
                <div class='success-card'>
                    <h3>📊 Average Demand</h3>
                    <h2>{avg_demand:.2f} MW</h2>
                    <p>Mean consumption</p>
                </div>
            """, unsafe_allow_html=True)
        with col3:
            total_demand = filtered_demand['demand_mw'].sum()
            st.markdown(f"""
                <div class='warning-card'>
                    <h3>⚡ Total Demand</h3>
                    <h2>{total_demand:.0f} MW</h2>
                    <p>Cumulative</p>
                </div>
            """, unsafe_allow_html=True)

        st.markdown("---")
        st.success(rp.format_peak(peak))

        st.markdown("### 📊 Top 10 Peak Demand Records")
        top_peaks = filtered_demand.sort_values('demand_mw', ascending=False).head(10)
        st.bar_chart(top_peaks.set_index('region')['demand_mw'], height=400, color='#3b82f6')
        with st.expander("📋 View Detailed Peak Data"):
            st.dataframe(top_peaks, use_container_width=True, height=300)

# ================================
# 📈 Outage Summary
# ================================
elif query == '📈 Outage Summary':
    st.markdown(f"## 📈 Outage Summary - {region}")

    filtered_outages = df_outages if region == 'All Regions' else df_outages[df_outages['region'] == region]

    if filtered_outages.empty:
        st.warning(f"No outage data available for region: {region}")
    else:
        out = an.summarize_outages_by_region(filtered_outages)
        st.info(rp.format_outage_summary(out))
        st.markdown("---")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"### 🔌 Outage Count by Region - {region}")
            st.bar_chart(filtered_outages['region'].value_counts(), height=400, color='#ef4444')
        with col2:
            st.markdown("### ⏱️ Outage Duration Stats")
            st.metric("Average Duration", f"{filtered_outages['outage_hours'].mean():.2f} hrs")
            st.metric("Max Duration", f"{filtered_outages['outage_hours'].max():.2f} hrs")
            st.metric("Min Duration", f"{filtered_outages['outage_hours'].min():.2f} hrs")
            st.line_chart(filtered_outages['outage_hours'].value_counts().sort_index(), height=300, color='#f59e0b')

        st.markdown("### 📋 Outage Records")
        st.dataframe(filtered_outages, use_container_width=True, height=300)

# ================================
# 📊 Demand Trends
# ================================
elif query == '📊 Demand Trends':
    st.markdown(f"## 📊 Demand Trend Analysis - {region}")

    filtered_demand = df_demand if region == 'All Regions' else df_demand[df_demand['region'] == region]
    time_col = 'timestamp' if 'timestamp' in filtered_demand.columns else 'date'

    if filtered_demand.empty:
        st.warning(f"No demand trend data found for region: {region}")
    elif time_col in filtered_demand.columns:
        sorted_df = filtered_demand.sort_values(time_col)
        st.line_chart(sorted_df.set_index(time_col)['demand_mw'], height=400)
    else:
        st.warning("No time column found for trend analysis.")

# ================================
# 🗺️ Regional Overview
# ================================
elif query == '🗺️ Regional Overview':
    st.markdown(f"## 🗺️ Regional Overview - {region}")

    filtered_demand = df_demand if region == 'All Regions' else df_demand[df_demand['region'] == region]
    filtered_outages = df_outages if region == 'All Regions' else df_outages[df_outages['region'] == region]

    if filtered_demand.empty and filtered_outages.empty:
        st.warning(f"No regional data available for {region}")
    else:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### 🔌 Outage Frequency")
            st.bar_chart(filtered_outages['region'].value_counts(), height=400, color='#ef4444')
        with col2:
            st.markdown("### ⚡ Average Demand")
            if not filtered_demand.empty:
                demand_avg = filtered_demand.groupby('region')['demand_mw'].mean().sort_values(ascending=False)
                st.bar_chart(demand_avg, height=400, color='#3b82f6')
            else:
                st.info("No demand data available.")

# ================================
# 📋 Raw Data Explorer
# ================================
else:
    st.markdown(f"## 📋 Raw Data Explorer - {region}")

    tab1, tab2 = st.tabs(["⚡ Demand Data", "🔌 Outage Data"])

    with tab1:
        st.markdown("### Energy Demand Dataset")
        filtered_demand = df_demand if region == 'All Regions' else df_demand[df_demand['region'] == region]

        if filtered_demand.empty:
            st.warning(f"No demand data available for {region}")
        else:
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("📊 Total Records", len(filtered_demand))
            with col2:
                st.metric("🗺️ Regions", filtered_demand['region'].nunique())
            with col3:
                st.metric("⚡ Avg Demand", f"{filtered_demand['demand_mw'].mean():.2f} MW")

            st.markdown("---")
            st.dataframe(filtered_demand, use_container_width=True, height=400)

            csv = filtered_demand.to_csv(index=False)
            st.download_button(
                label=f"📥 Download Demand Data ({region}) CSV",
                data=csv,
                file_name=f"demand_data_{region}.csv",
                mime="text/csv",
                use_container_width=True
            )

    with tab2:
        st.markdown("### Outage Records Dataset")
        filtered_outages = df_outages if region == 'All Regions' else df_outages[df_outages['region'] == region]

        if filtered_outages.empty:
            st.warning(f"No outage data available for {region}")
        else:
            col1, col2 = st.columns(2)
            with col1:
                st.metric("🔌 Total Outages", len(filtered_outages))
            with col2:
                if 'outage_hours' in filtered_outages.columns:
                    st.metric("⏱️ Avg Duration", f"{filtered_outages['outage_hours'].mean():.2f} hrs")

            st.markdown("---")
            st.dataframe(filtered_outages, use_container_width=True, height=400)

            csv = filtered_outages.to_csv(index=False)
            st.download_button(
                label=f"📥 Download Outage Data ({region}) CSV",
                data=csv,
                file_name=f"outage_data_{region}.csv",
                mime="text/csv",
                use_container_width=True
            )
