
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Business Insights - DataFlow",
    layout="wide"
)

# Load shared DataFlow CSS
css_file = Path(__file__).parent.parent / "style.css"

with open(css_file, encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.title("📈 Business Insights")
st.write("Discover useful insights from your business data.")

df = st.session_state.get("shared_data")

if df is not None:

    st.success(
        f"Using dataset: {st.session_state.get('dataset_name')}"
    )

    st.subheader("📊 Business Overview")

    numeric_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", len(df))
    col2.metric("Total Columns", len(df.columns))
    col3.metric("Numeric Columns", len(numeric_cols))

    st.divider()

    if numeric_cols:
        selected_metric = st.selectbox(
            "Select a business metric:",
            numeric_cols
        )

        total = df[selected_metric].sum()
        average = df[selected_metric].mean()
        maximum = df[selected_metric].max()
        minimum = df[selected_metric].min()

        st.subheader(f"Analysis of {selected_metric}")

        col1, col2 = st.columns(2)
        col1.metric("Total", f"{total:,.2f}")
        col2.metric("Average", f"{average:,.2f}")

        col3, col4 = st.columns(2)
        col3.metric("Maximum", f"{maximum:,.2f}")
        col4.metric("Minimum", f"{minimum:,.2f}")

    else:
        st.warning("No numeric columns found.")

    category_cols = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    if numeric_cols and category_cols:

        st.divider()
        st.subheader("🏆 Category Performance")

        category = st.selectbox(
            "Select a category:",
            category_cols
        )

        metric = st.selectbox(
            "Select a metric:",
            numeric_cols,
            key="business_metric"
        )

        summary = (
            df.groupby(category)[metric]
            .sum()
            .sort_values(ascending=False)
        )

        st.bar_chart(summary)

        st.write("Top Performing Category:")
        st.success(f"{summary.index[0]}")

    report = [
        "DATAFLOW BUSINESS INSIGHTS REPORT",
        f"Total Records: {len(df)}",
        f"Total Columns: {len(df.columns)}",
        f"Numeric Columns: {len(numeric_cols)}"
    ]

    if numeric_cols:
        for column in numeric_cols:
            report.append(
                f"{column}: Total = {df[column].sum():,.2f}, "
                f"Average = {df[column].mean():,.2f}"
            )

    st.divider()

    st.download_button(
        "📥 Download Business Insights Report",
        data="\n".join(report),
        file_name="DataFlow_Business_Insights.txt",
        mime="text/plain"
    )

else:
    st.info("Please upload your dataset from the Home page first.")
