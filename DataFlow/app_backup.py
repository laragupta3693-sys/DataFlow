
import streamlit as st
import pandas as pd
import plotly.express as px

from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# PAGE CONFIGURATION
st.set_page_config(
    page_title="DataFlow | Data Analytics",
    page_icon="📊",
    layout="wide"
)

# PHASE 7: PROFESSIONAL NAVIGATION

st.sidebar.title("🌐 DataFlow")
st.sidebar.caption("Your Smart Data Analytics Platform")

page = st.sidebar.radio(
    "Navigate",
    [
        "Home",
        "Data Cleaning",
        "Dashboard",
        "Business Insights",
        "Smart Recommendations",
        "Intelligent Analysis"
    ]
)

st.sidebar.divider()
st.sidebar.info("Upload your data and turn it into insights.")

# CUSTOM CSS
st.markdown("""
<style>
.stApp {
    background-color: #faf8ff;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1250px;
}
h1, h2, h3 {
    color: #19143c;
}
.hero {
    background: linear-gradient(120deg, #eee7ff, #ffffff);
    padding: 38px;
    border-radius: 20px;
    border: 1px solid #e4d9ff;
}
.hero h1 {
    font-size: 46px;
    margin-bottom: 10px;
}
.hero p {
    font-size: 17px;
    color: #55516b;
}
div.stButton > button {
    background: #6235d6;
    color: white;
    border-radius: 12px;
    border: none;
}
div.stButton > button:hover {
    background: #4821ad;
    color: white;
}
.feature {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #eee7ff;
    min-height: 145px;
}
</style>
""", unsafe_allow_html=True)

# NAVIGATION
col1, col2 = st.columns([2, 3])

with col1:
    st.markdown("## 📊 DataFlow")

with col2:
    st.markdown(
        "<div style='text-align:right; padding-top:12px;'>"
        "Home　　Features　　Dashboard　　About"
        "</div>",
        unsafe_allow_html=True
    )

st.divider()

# HERO SECTION
st.markdown("""
<div class="hero">
    <h1>Analyze. Visualize. Grow.</h1>
    <p>
    Turn your raw business data into meaningful insights.
    Upload your Excel or CSV files and discover your business performance.
    </p>
</div>
""", unsafe_allow_html=True)

st.write("")

# FILE UPLOAD
st.subheader("📂 Upload Your Data")
st.write("Start by uploading your business data.")

uploaded_file = st.file_uploader(
    "Choose your file",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    try:
        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.success("Your file has been uploaded successfully!")

        # DATA PREVIEW
        st.subheader("📋 Your Data Preview")
        st.dataframe(df.head(10), use_container_width=True)

        # DATA OVERVIEW
        st.subheader("📌 Data Overview")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Rows", len(df))
        c2.metric("Total Columns", len(df.columns))
        c3.metric(
            "Missing Values",
            int(df.isnull().sum().sum())
        )
        c4.metric(
            "Duplicate Rows",
            int(df.duplicated().sum())
        )

        # COLUMN INFORMATION
        st.subheader("Column Information")

        info = pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.astype(str).values,
            "Missing Values": df.isnull().sum().values
        })

        st.dataframe(info, use_container_width=True)

        st.divider()

        # PHASE 2: DATA ANALYSIS
        st.header("📈 Phase 2: Data Analysis")

        st.write(
            "Explore statistical results and discover patterns "
            "in your uploaded data."
        )

        numeric_df = df.select_dtypes(include="number")
        numeric_columns = numeric_df.columns.tolist()

        # STATISTICAL ANALYSIS
        st.subheader("📊 Statistical Summary")

        if numeric_columns:

            summary = numeric_df.describe().T
            summary.index.name = "Column"

            st.dataframe(
                summary,
                use_container_width=True
            )

            st.download_button(
                "⬇️ Download Statistical Summary",
                data=summary.to_csv().encode("utf-8"),
                file_name="dataflow_statistical_summary.csv",
                mime="text/csv"
            )

            st.divider()

            # SELECT NUMERIC COLUMN
            st.subheader("🔢 Detailed Numerical Analysis")

            selected_column = st.selectbox(
                "Select a numerical column",
                numeric_columns
            )

            values = numeric_df[selected_column].dropna()

            if not values.empty:

                a, b, c = st.columns(3)

                a.metric(
                    "Total / Sum",
                    f"{values.sum():,.2f}"
                )

                b.metric(
                    "Average / Mean",
                    f"{values.mean():,.2f}"
                )

                c.metric(
                    "Median",
                    f"{values.median():,.2f}"
                )

                d, e, f = st.columns(3)

                d.metric(
                    "Maximum",
                    f"{values.max():,.2f}"
                )

                e.metric(
                    "Minimum",
                    f"{values.min():,.2f}"
                )

                e_placeholder = values.std()

                f.metric(
                    "Standard Deviation",
                    f"{e_placeholder:,.2f}"
                    if pd.notna(e_placeholder)
                    else "Not available"
                )

                # HISTOGRAM
                st.subheader("Distribution Analysis")

                fig = px.histogram(
                    df,
                    x=selected_column,
                    title=f"Distribution of {selected_column}",
                    template="plotly_white",
                    color_discrete_sequence=["#7045d6"]
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

                # AUTOMATIC INSIGHTS
                st.subheader("💡 Automatic Insights")

                st.info(
                    f"The average value of {selected_column} "
                    f"is {values.mean():,.2f}."
                )

                st.success(
                    f"The highest value is {values.max():,.2f}."
                )

                st.warning(
                    f"The lowest value is {values.min():,.2f}."
                )

            st.divider()

            # CORRELATION ANALYSIS
            st.subheader("🔗 Correlation Analysis")

            if len(numeric_columns) >= 2:

                correlation = numeric_df.corr()

                fig_corr = px.imshow(
                    correlation,
                    text_auto=".2f",
                    color_continuous_scale="Purples",
                    title="Relationship Between Numerical Columns",
                    aspect="auto"
                )

                st.plotly_chart(
                    fig_corr,
                    use_container_width=True
                )

                st.caption(
                    "Correlation ranges from -1 to +1. "
                    "Correlation indicates association, not causation."
                )

            else:
                st.info(
                    "At least two numerical columns are required "
                    "for correlation analysis."
                )

        else:
            st.info(
                "No numerical columns were found. "
                "Upload data containing numerical values "
                "to perform statistical analysis."
            )

        st.divider()

        # CATEGORY ANALYSIS
        st.subheader("📂 Category Analysis")

        categorical_columns = df.select_dtypes(
            include=["object", "category", "string"]
        ).columns.tolist()

        if categorical_columns:

            selected_category = st.selectbox(
                "Select a category column",
                categorical_columns
            )

            category_counts = (
                df[selected_category]
                .fillna("Missing")
                .astype(str)
                .value_counts()
                .head(15)
                .reset_index()
            )

            category_counts.columns = [
                "Category",
                "Count"
            ]

            fig_category = px.bar(
                category_counts,
                x="Category",
                y="Count",
                title=f"Frequency of {selected_category}",
                color="Count",
                color_continuous_scale="Purples"
            )

            st.plotly_chart(
                fig_category,
                use_container_width=True
            )

            st.dataframe(
                category_counts,
                use_container_width=True
            )

        else:
            st.info("No categorical columns were found.")

    except Exception as error:
        st.error(f"Unable to analyze this file: {error}")

else:
    st.info("Upload a CSV or Excel file to begin your analysis.")

st.divider()

# ==============================
# PHASE 2: DATA CLEANING
# ==============================

st.divider()
st.header("🧹 Data Cleaning Center")

if uploaded_file is not None:

    st.subheader("1. Remove Duplicate Rows")

    duplicate_count = df.duplicated().sum()

    st.write(f"Duplicate rows found: {duplicate_count}")

    if st.button("Remove Duplicates"):
        df = df.drop_duplicates()
        st.success("Duplicate rows removed!")

    st.divider()

    st.subheader("2. Handle Missing Values")

    missing_count = df.isnull().sum().sum()

    st.write(f"Missing values found: {missing_count}")

    if st.button("Fill Missing Values"):
        for col in df.columns:
            if df[col].isnull().any():
                if pd.api.types.is_numeric_dtype(df[col]):
                    df[col] = df[col].fillna(df[col].median())
                else:
                    df[col] = df[col].fillna("Unknown")

        st.success("Missing values handled!")

    st.divider()

    st.subheader("3. Cleaned Data Preview")

    st.dataframe(df, use_container_width=True)

    st.divider()

    st.subheader("4. Download Cleaned Data")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Cleaned CSV",
        data=csv,
        file_name="cleaned_data.csv",
        mime="text/csv"
    )

else:
    st.info("Please upload a dataset to use Data Cleaning.")


# ==============================
# PHASE 3: INTERACTIVE DASHBOARD
# ==============================

st.divider()
st.header("📊 Business Analytics Dashboard")

if uploaded_file is not None:

    st.subheader("Dashboard Overview")

    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Records", len(df))
    col2.metric("Total Columns", len(df.columns))
    col3.metric("Missing Values", int(df.isnull().sum().sum()))
    col4.metric("Duplicate Rows", int(df.duplicated().sum()))

    st.divider()

    st.subheader("Create Your Own Chart")

    # Select columns
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    all_columns = df.columns.tolist()

    if len(numeric_columns) > 0:

        chart_type = st.selectbox(
            "Choose Chart Type",
            ["Bar Chart", "Line Chart", "Pie Chart", "Histogram"]
        )

        x_axis = st.selectbox(
            "Select X-axis",
            all_columns
        )

        y_axis = st.selectbox(
            "Select Y-axis",
            numeric_columns
        )

        if chart_type == "Bar Chart":
            fig = px.bar(df, x=x_axis, y=y_axis)

        elif chart_type == "Line Chart":
            fig = px.line(df, x=x_axis, y=y_axis)

        elif chart_type == "Pie Chart":
            pie_data = df.groupby(x_axis)[y_axis].sum().reset_index()
            fig = px.pie(
                pie_data,
                names=x_axis,
                values=y_axis
            )

        else:
            fig = px.histogram(df, x=y_axis)

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("Your dataset needs at least one numeric column to create charts.")

else:
    st.info("Upload a dataset to view your Business Analytics Dashboard.")

# END OF PHASE 3


# ==========================================
# PHASE 4 - AUTOMATED BUSINESS INSIGHTS
# ==========================================

st.divider()

st.header("🧠 Automated Business Insights")

if uploaded_file is not None and not df.empty:

    numeric_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if numeric_cols:

        st.write(
            "DataFlow automatically generates "
            "insights from your uploaded dataset."
        )

        selected_metric = st.selectbox(
            "Choose a business metric:",
            numeric_cols
        )

        total = df[selected_metric].sum()
        average = df[selected_metric].mean()
        maximum = df[selected_metric].max()
        minimum = df[selected_metric].min()

        # Business KPI cards
        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total", f"{total:,.2f}")
        c2.metric("Average", f"{average:,.2f}")
        c3.metric("Maximum", f"{maximum:,.2f}")
        c4.metric("Minimum", f"{minimum:,.2f}")

        st.subheader("📊 Category-wise Insights")

        category_cols = df.select_dtypes(
            include=["object", "category"]
        ).columns.tolist()

        if category_cols:

            selected_category = st.selectbox(
                "Select a category:",
                category_cols
            )

            grouped = (
                df.groupby(selected_category)[selected_metric]
                .sum()
                .sort_values(ascending=False)
                .reset_index()
            )

            st.dataframe(
                grouped,
                use_container_width=True
            )

            fig = px.bar(
                grouped,
                x=selected_category,
                y=selected_metric,
                title=f"{selected_metric} by {selected_category}"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            best = grouped.iloc[0]

            st.success(
                f"Top performing {selected_category}: "
                f"{best[selected_category]} "
                f"with {best[selected_metric]:,.2f}"
            )

        else:
            st.info("No category columns available.")

        # Generate downloadable business report
        st.divider()
        st.subheader("📥 Download Business Report")

        report = f"""
        DATAFLOW - BUSINESS INSIGHTS REPORT

        Total Records: {len(df)}
        Total Columns: {len(df.columns)}

        Selected Metric: {selected_metric}

        Total: {total:,.2f}
        Average: {average:,.2f}
        Maximum: {maximum:,.2f}
        Minimum: {minimum:,.2f}

        Generated by DataFlow.
        """

        st.download_button(
            label="Download Business Report",
            data=report,
            file_name="DataFlow_Business_Report.txt",
            mime="text/plain"
        )

    else:
        st.warning(
            "Your dataset needs numeric columns "
            "to generate business insights."
        )

else:
    st.info(
        "Please upload a dataset to generate business insights."
    )

# END OF PHASE 4


# PHASE 5: SMART BUSINESS RECOMMENDATIONS

st.divider()
st.header("💡 Smart Business Recommendations")

if uploaded_file is not None and not df.empty:

    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    category_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()

    if numeric_cols:
        selected_column = st.selectbox(
            "Choose a metric for recommendations:",
            numeric_cols,
            key="recommendation_metric"
        )

        total_value = df[selected_column].sum()
        average_value = df[selected_column].mean()

        st.subheader("📈 Business Performance")

        col1, col2 = st.columns(2)

        col1.metric("Total Value", f"{total_value:,.2f}")
        col2.metric("Average Value", f"{average_value:,.2f}")

        st.subheader("✅ Business Strengths")

        if total_value > 0:
            st.success(
                f"Your dataset shows a positive total value of {total_value:,.2f} "
                f"for {selected_column}."
            )
        else:
            st.info("Review this metric to understand the business performance.")

        st.subheader("⚠️ Areas to Review")

        missing_count = df.isnull().sum().sum()
        duplicate_count = df.duplicated().sum()

        if missing_count > 0:
            st.warning(f"Your dataset contains {missing_count} missing values.")

        if duplicate_count > 0:
            st.warning(f"Your dataset contains {duplicate_count} duplicate rows.")

        if missing_count == 0 and duplicate_count == 0:
            st.success("No missing values or duplicate rows were found.")

        st.subheader("💡 Recommendations")

        if missing_count > 0:
            st.write("• Clean missing values before making business decisions.")

        if duplicate_count > 0:
            st.write("• Remove duplicate records to improve data accuracy.")

        if category_cols:
            selected_category = st.selectbox(
                "Choose a category:",
                category_cols,
                key="recommendation_category"
            )

            category_performance = (
                df.groupby(selected_category)[selected_column]
                .sum()
                .sort_values(ascending=False)
            )

            if not category_performance.empty:
                top_category = category_performance.index[0]
                st.info(
                    f"Your highest-performing category is "
                    f"{top_category}, based on {selected_column}."
                )
                st.write(
                    "• Study the factors behind this category's performance "
                    "and consider applying useful practices elsewhere."
                )

    else:
        st.warning("No numeric columns found. Upload data containing numeric values.")

else:
    st.info("Upload a dataset to get business recommendations.")

# END OF PHASE 5

# PHASE 6: INTELLIGENT DATA ANALYSIS

st.divider()
st.header("🤖 Intelligent Data Analysis")

if uploaded_file is not None and not df.empty:

    st.subheader("📋 Dataset Summary")

    st.write(f"Your dataset contains **{df.shape[0]} rows** and **{df.shape[1]} columns**.")

    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    if numeric_cols:

        st.subheader("📊 Automatic Analysis")

        for column in numeric_cols:
            average = df[column].mean()
            maximum = df[column].max()
            minimum = df[column].min()

            st.markdown(f"### {column}")

            st.write(f"• Average: {average:,.2f}")
            st.write(f"• Highest value: {maximum:,.2f}")
            st.write(f"• Lowest value: {minimum:,.2f}")

            if maximum > average:
                st.info(f"{column} has values above its average.")

        st.subheader("🔍 Data Quality Analysis")

        missing_values = df.isnull().sum().sum()
        duplicate_rows = df.duplicated().sum()

        st.write(f"Missing values: **{missing_values}**")
        st.write(f"Duplicate rows: **{duplicate_rows}**")

        if missing_values == 0 and duplicate_rows == 0:
            st.success("Your dataset has no missing values or duplicate rows.")
        else:
            st.warning("Your dataset needs some cleaning.")

    else:
        st.warning("No numerical columns found for automatic analysis.")

else:
    st.info("Please upload a dataset to begin intelligent analysis.")

# END OF PHASE 6

# FEATURES
st.subheader("✨ What DataFlow Offers")

f1, f2, f3 = st.columns(3)

with f1:
    st.markdown("""
    <div class="feature">
    <h3>🧹 Data Cleaning</h3>
    <p>Remove duplicates, identify missing values and organize data.</p>
    </div>
    """, unsafe_allow_html=True)

with f2:
    st.markdown("""
    <div class="feature">
    <h3>📈 Data Analysis</h3>
    <p>Discover trends, patterns and important business insights.</p>
    </div>
    """, unsafe_allow_html=True)

with f3:
    st.markdown("""
    <div class="feature">
    <h3>📊 Dashboards</h3>
    <p>Turn your data into interactive charts and visual reports.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.divider()

st.markdown(
    "<h3 style='text-align:center;'>"
    "Analyze Today. Grow Tomorrow. 💜"
    "</h3>",
    unsafe_allow_html=True
)
