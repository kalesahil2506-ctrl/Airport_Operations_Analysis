
import streamlit as st
import pandas as pd
import plotly.express as px

# Page settings
st.set_page_config(
    page_title="Airport Operations Analysis",
    page_icon="✈️",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("cleaned_flight_data.csv")

df = load_data()

# Title
st.title("✈️ Airport Operations Analysis")
st.markdown("### Flight Performance & Delay Analytics Dashboard")

# Clean data
df["dep_delay"] = pd.to_numeric(df["dep_delay"], errors="coerce")
df["arr_delay"] = pd.to_numeric(df["arr_delay"], errors="coerce")
df["cancelled"] = pd.to_numeric(df["cancelled"], errors="coerce")
df["month"] = pd.to_numeric(df["month"], errors="coerce")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

airlines = sorted(df["op_unique_carrier"].dropna().unique())

selected_airlines = st.sidebar.multiselect(
    "Select Airlines",
    airlines,
    default=airlines
)

months = sorted(df["month"].dropna().unique())

selected_months = st.sidebar.multiselect(
    "Select Months",
    months,
    default=months
)

filtered_df = df[
    (df["op_unique_carrier"].isin(selected_airlines)) &
    (df["month"].isin(selected_months))
]

# KPI calculations
total_flights = len(filtered_df)

avg_dep_delay = filtered_df["dep_delay"].mean()
avg_arr_delay = filtered_df["arr_delay"].mean()

cancelled_flights = (
    filtered_df["cancelled"].fillna(0).eq(1).sum()
)

# KPI cards
st.subheader("📊 Flight Performance Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Flights", f"{total_flights:,}")
c2.metric("Avg Departure Delay", f"{avg_dep_delay:.2f} min" if pd.notna(avg_dep_delay) else "N/A")
c3.metric("Avg Arrival Delay", f"{avg_arr_delay:.2f} min" if pd.notna(avg_arr_delay) else "N/A")
c4.metric("Cancelled Flights", f"{cancelled_flights:,}")

st.divider()

# Airline analysis
st.subheader("✈️ Airline-wise Performance")

airline_data = (
    filtered_df.groupby("op_unique_carrier", as_index=False)
    .agg(
        Average_Departure_Delay=("dep_delay", "mean"),
        Average_Arrival_Delay=("arr_delay", "mean"),
        Total_Flights=("op_carrier_fl_num", "count")
    )
)

fig1 = px.bar(
    airline_data,
    x="op_unique_carrier",
    y="Average_Arrival_Delay",
    color="Average_Arrival_Delay",
    title="Average Arrival Delay by Airline",
    labels={
        "op_unique_carrier": "Airline",
        "Average_Arrival_Delay": "Delay (Minutes)"
    }
)

st.plotly_chart(fig1, use_container_width=True)

# Monthly trends
st.subheader("📅 Monthly Flight Trends")

monthly_data = (
    filtered_df.groupby("month")
    .size()
    .reset_index(name="Total_Flights")
)

fig2 = px.line(
    monthly_data,
    x="month",
    y="Total_Flights",
    markers=True,
    title="Total Flights by Month"
)

st.plotly_chart(fig2, use_container_width=True)

# Delay reasons
st.subheader("⏱️ Flight Delay Reasons")

delay_columns = [
    "carrier_delay",
    "weather_delay",
    "nas_delay",
    "security_delay",
    "late_aircraft_delay"
]

delay_data = filtered_df[delay_columns].fillna(0).sum().reset_index()

delay_data.columns = ["Delay_Reason", "Total_Delay_Minutes"]

fig3 = px.bar(
    delay_data,
    x="Delay_Reason",
    y="Total_Delay_Minutes",
    color="Delay_Reason",
    title="Total Delay Minutes by Reason"
)

st.plotly_chart(fig3, use_container_width=True)

# Cancellation analysis
st.subheader("❌ Cancellation Analysis")

cancellation_data = (
    filtered_df["cancelled"]
    .fillna(0)
    .value_counts()
    .reset_index()
)

cancellation_data.columns = ["Status", "Flights"]

cancellation_data["Status"] = cancellation_data["Status"].map({
    0: "Not Cancelled",
    1: "Cancelled"
})

fig4 = px.pie(
    cancellation_data,
    names="Status",
    values="Flights",
    title="Flight Cancellation Distribution"
)

st.plotly_chart(fig4, use_container_width=True)

# Route analysis
st.subheader("🛫 Top 10 Flight Routes")

route_data = (
    filtered_df.groupby(["origin", "dest"])
    .size()
    .reset_index(name="Total_Flights")
    .sort_values("Total_Flights", ascending=False)
    .head(10)
)

fig5 = px.bar(
    route_data,
    x="origin",
    y="Total_Flights",
    color="dest",
    title="Top 10 Busiest Flight Routes",
    hover_data=["dest"]
)

st.plotly_chart(fig5, use_container_width=True)

# Dataset preview
st.subheader("📋 Flight Dataset Preview")

st.dataframe(filtered_df.head(100), use_container_width=True)

# Download filtered data
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Filtered Flight Data",
    data=csv,
    file_name="airport_analysis.csv",
    mime="text/csv"
)

st.success("Airport Operations Analysis Dashboard Loaded Successfully!")
