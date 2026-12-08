
import streamlit as st
import pandas as pd
import plotly.express as px
from io import BytesIO
from pathlib import Path

st.set_page_config(
    page_title="Dashboard - DataFlow",
    layout="wide"
)

# Load shared DataFlow CSS
css_file = Path(__file__).parent.parent / "style.css"

with open(css_file, encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.title("📊 DataFlow Dashboard")
st.write("Explore your business data through interactive visualizations.")

df = st.session_state.get("shared_data")

if df is not None:
    st.success(
        f"Using dataset: {st.session_state.get('dataset_name')}"
    )
    try:
        st.success("Dataset uploaded successfully!")

        numeric_cols = df.select_dtypes(
            include="number"
        ).columns.tolist()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Records", len(df))
        col2.metric("Total Columns", len(df.columns))
        col3.metric("Numeric Columns", len(numeric_cols))

        st.divider()

        st.subheader("📋 Data Preview")
        st.dataframe(df.head(10), use_container_width=True)

        if numeric_cols:
            st.divider()
            st.subheader("📈 Key Performance Indicators")

            selected_metric = st.selectbox(
                "Select a metric:",
                numeric_cols
            )

            metric_total = df[selected_metric].sum()
            metric_average = df[selected_metric].mean()

            col1, col2 = st.columns(2)

            col1.metric("Total", f"{metric_total:,.2f}")
            col2.metric("Average", f"{metric_average:,.2f}")

            st.divider()
            st.subheader("📊 Create Your Chart")

            chart_type = st.selectbox(
                "Choose chart type:",
                ["Bar Chart", "Line Chart", "Pie Chart", "Histogram"]
            )

            category_cols = df.select_dtypes(
                include=["object", "category"]
            ).columns.tolist()

            if chart_type == "Histogram":
                fig = px.histogram(
                    df,
                    x=selected_metric,
                    title=f"Distribution of {selected_metric}"
                )

            elif category_cols:
                x_axis = st.selectbox(
                    "Choose category for X-axis:",
                    category_cols
                )

                if chart_type == "Pie Chart":
                    chart_data = (
                        df.groupby(x_axis)[selected_metric]
                        .sum()
                        .reset_index()
                    )

                    fig = px.pie(
                        chart_data,
                        names=x_axis,
                        values=selected_metric,
                        title=f"{selected_metric} by {x_axis}"
                    )

                else:
                    chart_data = (
                        df.groupby(x_axis)[selected_metric]
                        .sum()
                        .reset_index()
                    )

                    if chart_type == "Bar Chart":
                        fig = px.bar(
                            chart_data,
                            x=x_axis,
                            y=selected_metric,
                            title=f"{selected_metric} by {x_axis}"
                        )
                    else:
                        fig = px.line(
                            chart_data,
                            x=x_axis,
                            y=selected_metric,
                            title=f"{selected_metric} by {x_axis}"
                        )

            else:
                st.warning(
                    "This chart needs a categorical column."
                )
                fig = None

            if fig is not None:
                st.plotly_chart(fig, use_container_width=True)

        else:
            st.warning("No numeric columns found for charts.")

    except Exception as e:
        st.error(f"Unable to analyse file: {e}")

else:
    st.info("Please upload your dataset from the Home page first.")