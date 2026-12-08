
import streamlit as st
import pandas as pd
from io import BytesIO
from pathlib import Path

st.set_page_config(
    page_title="Data Cleaning - DataFlow",
    layout="wide"
)

# Load shared DataFlow CSS
css_file = Path(__file__).parent.parent / "style.css"

with open(css_file, encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.title("🧹 Data Cleaning")
st.write("Upload, clean and download your dataset.")

df = st.session_state.get("shared_data")

if df is not None:
    st.success(
        f"Using dataset: {st.session_state.get('dataset_name')}"
    )
    try:
        pass
        st.subheader("Original Data")
        st.dataframe(df, use_container_width=True)

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Rows", len(df))
        col2.metric("Missing Values", int(df.isnull().sum().sum()))
        col3.metric("Duplicate Rows", int(df.duplicated().sum()))

        st.divider()
        st.subheader("Clean Your Data")

        if st.button("Remove Duplicate Rows"):
            df = df.drop_duplicates()
            st.success("Duplicate rows removed!")

        missing_action = st.selectbox(
            "Choose how to handle missing values:",
            [
                "Keep missing values",
                "Remove rows with missing values",
                "Fill numeric missing values with mean"
            ]
        )

        if st.button("Apply Cleaning"):
            if missing_action == "Remove rows with missing values":
                df = df.dropna()

            elif missing_action == "Fill numeric missing values with mean":
                numeric_cols = df.select_dtypes(
                    include="number"
                ).columns

                df[numeric_cols] = df[numeric_cols].fillna(
                    df[numeric_cols].mean()
                )

            st.success("Cleaning operation completed!")

        st.subheader("Cleaned Data")
        st.dataframe(df, use_container_width=True)

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "📥 Download Cleaned CSV",
            data=csv_data,
            file_name="DataFlow_Cleaned_Data.csv",
            mime="text/csv"
        )

    except Exception as e:
        st.error(f"Unable to process file: {e}")

else:
    st.info("Please upload your dataset from the Home page first.")
