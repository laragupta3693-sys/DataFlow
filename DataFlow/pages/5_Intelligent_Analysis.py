
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Intelligent Analysis - DataFlow",
    layout="wide"
)

# Load shared DataFlow CSS
css_file = Path(__file__).parent.parent / "style.css"

with open(css_file, encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.title("🤖 Intelligent Data Analysis")
st.write("Automatically analyse your dataset and discover useful patterns.")

df = st.session_state.get("shared_data")

if df is not None:

    st.success(
        f"Using dataset: {st.session_state.get('dataset_name')}"
    )

    st.subheader("📋 Dataset Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Missing Values", int(df.isnull().sum().sum()))

    st.divider()

    numeric_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if numeric_cols:

        st.subheader("📊 Automatic Numerical Analysis")

        for column in numeric_cols:

            with st.expander(f"Analysis: {column}"):

                st.write(f"Average: {df[column].mean():,.2f}")
                st.write(f"Maximum: {df[column].max():,.2f}")
                st.write(f"Minimum: {df[column].min():,.2f}")
                st.write(f"Total: {df[column].sum():,.2f}")
                st.write(f"Standard Deviation: {df[column].std():,.2f}")

        st.divider()

        st.subheader("📈 Correlation Analysis")

        if len(numeric_cols) >= 2:

            correlation = df[numeric_cols].corr()

            st.dataframe(
                correlation,
                use_container_width=True
            )

        else:
            st.info(
                "At least two numeric columns are needed "
                "for correlation analysis."
            )

    else:
        st.warning("No numeric columns found.")

    st.divider()

    st.subheader("🔍 Data Quality Analysis")

    missing = int(df.isnull().sum().sum())
    duplicates = int(df.duplicated().sum())

    col1, col2 = st.columns(2)

    col1.metric("Missing Values", missing)
    col2.metric("Duplicate Rows", duplicates)

    if missing == 0 and duplicates == 0:
        st.success("No missing values or duplicate rows detected.")
    else:
        st.warning("Your dataset may need cleaning.")

    st.divider()

    st.subheader("📝 Automatic Summary")

    st.write(
        f"Your dataset contains {len(df)} records "
        f"and {len(df.columns)} columns."
    )

    st.write(
        f"It contains {len(numeric_cols)} numerical columns "
        "available for statistical analysis."
    )

    st.info(
        "This version uses Python statistics and rules. "
        "A real AI model can be integrated in a future upgrade."
    )

else:
    st.info(
        "Please upload your dataset from the Home page first."
    )
