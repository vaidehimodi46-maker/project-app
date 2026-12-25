
import streamlit as st
import pandas as pd
import plotly.express as px
import statistics

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Weekly Sales Analytics",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background-color: #f5f6fa;
}
[data-testid="stSidebar"] {
    background-color: #202b46;
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #202b46;
}
.subtitle {
    color: #778198;
    font-size: 15px;
}
.kpi-card {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border-left: 5px solid #7257d5;
    box-shadow: 0 3px 12px rgba(0,0,0,0.05);
}
.kpi-label {
    color: #778198;
    font-size: 14px;
}
.kpi-value {
    color: #202b46;
    font-size: 27px;
    font-weight: bold;
}
.section-title {
    color: #202b46;
    font-size: 22px;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
try:
    df = pd.read_excel(
        "Weekly_Sales_Summary.xlsx",
        sheet_name="Sales Data"
    )
except Exception as e:
    st.error(f"Unable to load Excel file: {e}")
    st.stop()

# ---------------- DATA VALIDATION ----------------
if "Sales (Units)" not in df.columns or "Day" not in df.columns:
    st.error("Required columns 'Day' and 'Sales (Units)' are missing.")
    st.stop()

df["Sales (Units)"] = pd.to_numeric(
    df["Sales (Units)"], errors="coerce"
)
df = df.dropna(subset=["Day", "Sales (Units)"])

if df.empty:
    st.error("No valid sales data found.")
    st.stop()

sales = df["Sales (Units)"]

# ---------------- CALCULATIONS ----------------
total_sales = sales.sum()
max_sales = sales.max()
min_sales = sales.min()
mean_sales = sales.mean()
median_sales = sales.median()
std_sales = sales.std()
mode_sales = sales.mode().iloc[0]

# ---------------- SIDEBAR ----------------
st.sidebar.title("📊 WEEKLYTICS")
st.sidebar.caption("Sales Intelligence Dashboard")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Overview",
        "📈 Sales Analysis",
        "📊 Statistics",
        "📋 Sales Records"
    ]
)

st.sidebar.divider()
st.sidebar.success("Dataset Connected")
st.sidebar.caption("Source: Weekly Sales Excel")

# ---------------- HEADER ----------------
st.markdown(
    '<p class="main-title">Weekly Sales Dashboard</p>',
    unsafe_allow_html=True
)
st.markdown(
    '<p class="subtitle">Monitor, analyze and understand your weekly sales performance.</p>',
    unsafe_allow_html=True
)

st.divider()

# =================================================
# OVERVIEW PAGE
# =================================================
if page == "🏠 Overview":

    st.subheader("Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="kpi-card">
        <div class="kpi-label">Total Sales</div>
        <div class="kpi-value">{total_sales:,.0f}</div>
        <div class="kpi-label">Units Sold</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="kpi-card">
        <div class="kpi-label">Average Sales</div>
        <div class="kpi-value">{mean_sales:,.1f}</div>
        <div class="kpi-label">Units / Day</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="kpi-card">
        <div class="kpi-label">Highest Sales</div>
        <div class="kpi-value">{max_sales:,.0f}</div>
        <div class="kpi-label">Maximum Units</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="kpi-card">
        <div class="kpi-label">Lowest Sales</div>
        <div class="kpi-value">{min_sales:,.0f}</div>
        <div class="kpi-label">Minimum Units</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    left, right = st.columns([2, 1])

    with left:
        st.subheader("Daily Sales Trend")

        fig = px.line(
            df,
            x="Day",
            y="Sales (Units)",
            markers=True,
            template="plotly_white",
            color_discrete_sequence=["#7257d5"]
        )

        fig.update_layout(
            height=370,
            xaxis_title="Day",
            yaxis_title="Sales (Units)"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("Sales Distribution")

        pie = px.pie(
            df,
            names="Day",
            values="Sales (Units)",
            hole=0.55,
            template="plotly_white",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )

        pie.update_layout(height=370)
        st.plotly_chart(pie, use_container_width=True)

# =================================================
# SALES ANALYSIS PAGE
# =================================================
elif page == "📈 Sales Analysis":

    st.subheader("Weekly Sales Analysis")

    chart_type = st.selectbox(
        "Select Chart Type",
        ["Bar Chart", "Line Chart", "Area Chart", "Pie Chart"]
    )

    if chart_type == "Bar Chart":
        fig = px.bar(
            df,
            x="Day",
            y="Sales (Units)",
            color="Day",
            text="Sales (Units)",
            template="plotly_white"
        )

    elif chart_type == "Line Chart":
        fig = px.line(
            df,
            x="Day",
            y="Sales (Units)",
            markers=True,
            template="plotly_white"
        )

    elif chart_type == "Area Chart":
        fig = px.area(
            df,
            x="Day",
            y="Sales (Units)",
            template="plotly_white"
        )

    else:
        fig = px.pie(
            df,
            names="Day",
            values="Sales (Units)",
            hole=0.4
        )

    fig.update_layout(height=480)
    st.plotly_chart(fig, use_container_width=True)

    best_day = df.loc[df["Sales (Units)"].idxmax(), "Day"]
    st.success(f"🏆 Best Sales Day: {best_day}")

# =================================================
# STATISTICS PAGE
# =================================================
elif page == "📊 Statistics":

    st.subheader("Mathematical Calculations")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Sales", f"{total_sales:,.2f}")
        st.metric("Maximum Sales", f"{max_sales:,.2f}")
        st.metric("Minimum Sales", f"{min_sales:,.2f}")
        st.metric("Mean Sales", f"{mean_sales:,.2f}")

    with col2:
        st.metric("Mode Sales", f"{mode_sales:,.2f}")
        st.metric("Median Sales", f"{median_sales:,.2f}")
        st.metric(
            "Standard Deviation",
            f"{std_sales:,.2f}" if pd.notna(std_sales) else "N/A"
        )
        st.metric("Total Records", len(df))

    st.info(
        "All mathematical calculations are generated "
        "from the Excel dataset using Pandas and Statistics."
    )

# =================================================
# SALES RECORDS PAGE
# =================================================
elif page == "📋 Sales Records":

    st.subheader("Complete Sales Records")

    search = st.text_input("🔍 Search Day")

    if search:
        filtered_df = df[
            df["Day"].astype(str).str.contains(
                search, case=False, na=False
            )
        ]
    else:
        filtered_df = df

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.caption(f"Showing {len(filtered_df)} records")

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download Sales Report",
        data=csv,
        file_name="Weekly_Sales_Report.csv",
        mime="text/csv"
    )

# ---------------- FOOTER ----------------
st.divider()

st.markdown(
    "<center style='color:#8992a5;'>"
    "WEEKLYTICS | Weekly Sales Intelligence Dashboard"
    "</center>",
    unsafe_allow_html=True
)
