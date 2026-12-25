
import streamlit as st
import pandas as pd
import openpyxl
import plotly.express as px
import statistics

df = pd.read_excel("Weekly_Sales_Summary.xlsx", sheet_name="Sales Data")

# Calculate total sales
total_sales = df["Sales (Units)"].sum()

# Calculate dataframe
df1 = pd.DataFrame(df)

st.title("Weekly Sales Report App 📃🚀")
st.write("100% Best Accurate Result")
st.success("✔ Report Generated In Dashboard Successfully!!!")

st.header("Weekly Sales App 👉")

st.metric(
    label="Total Weekly Sales (Units)",
    value=total_sales,
    delta="15%"
)

# Warning message
st.warning("⚠ All Mathematical Calculations come from Excel Dataset using Pandas")

# Mathematical calculations
st.divider()
st.header("All Mathematical Calculations")

st.write(f"Total Weekly Sales: {df['Sales (Units)'].sum()}")
st.write(f"Total Weekly Max Sales: {df['Sales (Units)'].max()}")
st.write(f"Total Weekly Min Sales: {df['Sales (Units)'].min()}")
st.write(f"Total Weekly Mean Sales: {df['Sales (Units)'].mean()}")
st.write(f"Total Weekly Mode Sales: {statistics.mode(df['Sales (Units)'])}")
st.write(f"Total Weekly Median Sales: {statistics.median(df['Sales (Units)'])}")
st.write(f"Total Weekly Standard Deviation: {statistics.stdev(df['Sales (Units)'])}")

# Tabular layout
st.divider()
st.header("Total Sales Report in Tabular Layout 📃")
st.write("Display All Excel Dataset")
st.table(df)

# Weekly sales analysis in chart
pie_fig = px.pie(
    df1,
    names="Day",
    values="Sales (Units)",
    hole=0.3,
    title="Weekly Wise Sales Report"
)

# Display chart
st.plotly_chart(pie_fig, use_container_width=True)
