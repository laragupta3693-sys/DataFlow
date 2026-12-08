
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Smart Recommendations - DataFlow",
    layout="wide"
)

# Load shared DataFlow CSS
css_file = Path(__file__).parent.parent / "style.css"

with open(css_file, encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.title("💡 Smart Business Recommendations")
st.write("Discover opportunities to improve business performance.")

df = st.session_state.get("shared_data")

if df is not None:

    st.success(
        f"Using dataset: {st.session_state.get('dataset_name')}"
    )

    st.subheader("📊 Dataset Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", len(df))
    col2.metric("Total Columns", len(df.columns))
    col3.metric(
        "Missing Values",
        int(df.isnull().sum().sum())
    )

    st.divider()

    st.subheader("🔍 Data Quality Recommendations")

    missing = int(df.isnull().sum().sum())
    duplicates = int(df.duplicated().sum())

    if missing > 0:
        st.warning(
            f"Found {missing} missing values. "
            "Consider cleaning your dataset."
        )
    else:
        st.success("No missing values found.")

    if duplicates > 0:
        st.warning(
            f"Found {duplicates} duplicate rows. "
            "Consider removing duplicates."
        )
    else:
        st.success("No duplicate rows found.")

    st.divider()

    numeric_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if numeric_cols:

        st.subheader("📈 Business Performance")

        selected_metric = st.selectbox(
            "Choose a business metric:",
            numeric_cols
        )

        average = df[selected_metric].mean()
        maximum = df[selected_metric].max()
        minimum = df[selected_metric].min()

        col1, col2, col3 = st.columns(3)

        col1.metric("Average", f"{average:,.2f}")
        col2.metric("Maximum", f"{maximum:,.2f}")
        col3.metric("Minimum", f"{minimum:,.2f}")

        st.subheader("💡 Recommendations")

        if average > 0:
            st.success(
                f"{selected_metric} has a positive average. "
                "Continue monitoring this metric."
            )
        elif average < 0:
            st.warning(
                f"{selected_metric} has a negative average. "
                "Investigate the factors affecting it."
            )
        else:
            st.info(
                f"{selected_metric} has an average of zero. "
                "Review this metric further."
            )

        if maximum > minimum:
            st.info(
                "There is variation in this metric. "
                "Explore which products or regions "
                "contribute most to the difference."
            )

    else:
        st.warning("No numeric columns available.")

    st.info(
        "These recommendations are generated using "
        "Python rules and statistics, not an AI model."
    )

else:
    st.info(
        "Please upload your dataset from the Home page first."
    )
