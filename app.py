import streamlit as st
import pandas as pd
import plotly.express as px

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="ITSM Analytics Dashboard", layout="wide")

# --- LOAD DATA ---
@st.cache_data
def load_data():
    df = pd.read_csv('it_support_tickets.zip')
    df['open_date'] = pd.to_datetime(df['open_date'])
    # Standardize column name to match your analysis
    df = df.rename(columns={'product_area': 'category'})
    return df

df = load_data()

# --- SIDEBAR FILTERS (Requirement: Interactive Subset) ---
st.sidebar.header("Filter Options")
selected_priority = st.sidebar.multiselect(
    "Select Priority Level:",
    options=df["priority"].unique(),
    default=df["priority"].unique()
)

selected_region = st.sidebar.multiselect(
    "Select Region:",
    options=df["region"].dropna().unique(),
    default=df["region"].dropna().unique()
)

# Apply filters to the data
filtered_df = df[(df["priority"].isin(selected_priority)) & (df["region"].isin(selected_region))]

# --- MAIN DASHBOARD AREA ---
st.title("🎫 IT Service Desk Performance Insights")
st.markdown("Interactive analysis of support tickets for business optimization.")

# Key Performance Indicators (KPIs)
col1, col2, col3 = st.columns(3)
col1.metric("Total Tickets", len(filtered_df))
col2.metric("Avg Resolution (Hrs)", f"{filtered_df['resolution_time_hours'].mean():.1f}")
col3.metric("Avg CSAT Score", f"{filtered_df['csat_score'].mean():.2f}")

st.divider()

# Visualizations
left_col, right_col = st.columns(2)

with left_col:
    st.subheader("Ticket Volume by Category")
    fig1 = px.bar(filtered_df['category'].value_counts().reset_index(), 
                  x='category', y='count', color='category', 
                  color_discrete_sequence=px.colors.qualitative.Pastel)
    st.plotly_chart(fig1, use_container_width=True)

with right_col:
    st.subheader("Customer Sentiment Distribution")
    fig2 = px.pie(filtered_df, names="customer_sentiment", hole=0.4,
                  color_discrete_sequence=px.colors.sequential.RdBu)
    st.plotly_chart(fig2, use_container_width=True)