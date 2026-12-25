
# =====================================
# WEEKLYTICS - SALES ANALYTICS DASHBOARD
# =====================================

# 1. IMPORT LIBRARIES

import streamlit as st
import pandas as pd
import openpyxl
import plotly.express as px
import statistics

# 2. PAGE CONFIGURATION

st.set_page_config(
    page_title="Weeklytics | Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# 3. READ EXCEL DATA

df = pd.read_excel(
    "Weekly_Sales_Summary.xlsx",
    sheet_name="Sales Data"
)

# 4. CALCULATIONS

total_sales = df["Sales (Units)"].sum()

df1 = pd.DataFrame(df)

# 5. CUSTOM CSS DESIGN

st.markdown("""
<style>

.stApp {
    background-color: #F5F5EF;
}

[data-testid="stSidebar"] {
    background-color: #173D32;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.main-title {
    color: #183B32;
    font-size: 38px;
    font-weight: 850;
}

.subtitle {
    color: #788078;
    font-size: 15px;
}

.card {
    padding: 23px;
    border-radius: 18px;
    min-height: 145px;
    box-shadow: 0 8px 22px rgba(0,0,0,0.10);
    color: white;
}

.card h4 {
    font-size: 14px;
    font-weight: 650;
    margin: 0;
    color: white;
}

.card h1 {
    font-size: 34px;
    font-weight: 850;
    margin: 16px 0 5px 0;
    color: white;
}

.card p {
    font-size: 12px;
    margin: 0;
    color: white;
}

.green {
    background: linear-gradient(135deg,#174B39,#32966D);
}

.orange {
    background: linear-gradient(135deg,#D97835,#F2AB61);
}

.purple {
    background: linear-gradient(135deg,#5944A4,#9279D8);
}

.blue {
    background: linear-gradient(135deg,#237A83,#55B7B4);
}

.section-heading {
    color: #183B32;
    font-size: 24px;
    font-weight: 750;
}

</style>
""", unsafe_allow_html=True)

# 6. SIDEBAR NAVIGATION

st.sidebar.markdown("# 🌿 WEEKLYTICS")
st.sidebar.caption("BUSINESS INTELLIGENCE")

st.sidebar.divider()

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "🏠 Overview",
        "📊 Performance Analytics",
        "📋 Sales Records"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### About")
st.sidebar.caption("Weekly Sales Intelligence")
st.sidebar.caption("Powered by Python & Streamlit")

# 7. PAGE 1 - OVERVIEW

if page == "🏠 Overview":

    st.markdown(
        '<div class="main-title">Welcome to Weeklytics 👋</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Your weekly business performance at a glance.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.success("✔ Weekly Sales Report Generated Successfully!")

    st.markdown(
        '<div class="section-heading">Business Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="card green">
            <h4>💰 TOTAL SALES</h4>
            <h1>{total_sales}</h1>
            <p>Total units sold</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="card orange">
            <h4>🚀 MAXIMUM SALES</h4>
            <h1>{df['Sales (Units)'].max()}</h1>
            <p>Highest units sold</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="card purple">
            <h4>📉 MINIMUM SALES</h4>
            <h1>{df['Sales (Units)'].min()}</h1>
            <p>Lowest units sold</p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="card blue">
            <h4>📊 AVERAGE SALES</h4>
            <h1>{df['Sales (Units)'].mean():.2f}</h1>
            <p>Average units sold</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Weekly Sales Summary")

    st.write(
        "Explore your weekly sales performance "
        "and understand your business insights."
    )

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

# 8. PAGE 2 - PERFORMANCE ANALYTICS

elif page == "📊 Performance Analytics":

    st.title("Performance Analytics 📊")

    st.write("Detailed analysis of weekly sales performance.")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Weekly Sales Distribution")

        pie_fig = px.pie(
            df1,
            names="Day",
            values="Sales (Units)",
            hole=0.55,
            color_discrete_sequence=px.colors.qualitative.Bold
        )

        st.plotly_chart(
            pie_fig,
            use_container_width=True
        )

    with col2:

        st.subheader("Daily Sales Comparison")

        bar_fig = px.bar(
            df1,
            x="Day",
            y="Sales (Units)",
            text="Sales (Units)",
            color="Sales (Units)",
            color_continuous_scale="Tealgrn"
        )

        st.plotly_chart(
            bar_fig,
            use_container_width=True
        )

    st.divider()

    st.subheader("Statistical Analysis")

    a, b, c = st.columns(3)

    a.metric(
        "Mean Sales",
        f"{df['Sales (Units)'].mean():.2f}"
    )

    b.metric(
        "Median Sales",
        statistics.median(df["Sales (Units)"])
    )

    c.metric(
        "Mode Sales",
        statistics.mode(df["Sales (Units)"])
    )

    st.metric(
        "Standard Deviation",
        f"{statistics.stdev(df['Sales (Units)']):.2f}"
    )

    st.divider()

    st.subheader("Weekday vs Weekend Sales")

    day_type = (
        df.groupby("Day Type")["Sales (Units)"]
        .sum()
        .reset_index()
    )

    day_fig = px.bar(
        day_type,
        x="Day Type",
        y="Sales (Units)",
        color="Day Type",
        text="Sales (Units)"
    )

    st.plotly_chart(
        day_fig,
        use_container_width=True
    )

# 9. PAGE 3 - SALES RECORDS

elif page == "📋 Sales Records":

    st.title("Sales Records 📋")

    st.write("Complete details of your weekly Excel dataset.")

    st.divider()

    st.subheader("All Sales Records")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Dataset Information")

    x, y, z = st.columns(3)

    x.metric("Total Records", len(df))

    y.metric(
        "Total Products",
        df["Product"].nunique()
    )

    z.metric("Total Sales", total_sales)

    st.divider()

    st.subheader("Download Sales Report")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Sales Report",
        data=csv,
        file_name="Weekly_Sales_Report.csv",
        mime="text/csv"
    )

# 10. FOOTER

st.divider()

st.markdown("""
<center>
    <p style="color:#788078;">
    © 2026 WEEKLYTICS |
    Weekly Sales Intelligence Dashboard
    </p>
    <p style="color:#788078;">
    Powered by Python • Pandas • Streamlit • Plotly
    </p>
</center>
""", unsafe_allow_html=True)
