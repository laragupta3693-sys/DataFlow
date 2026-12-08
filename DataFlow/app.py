import streamlit as st
import pandas as pd
from io import BytesIO
from pathlib import Path

st.set_page_config(
    page_title="DataFlow | Smart Data Analytics",
    page_icon="📊",
    layout="wide"
)

# Load shared DataFlow CSS
css_file = Path(__file__).parent / "style.css"

with open(css_file, encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

if "shared_data" not in st.session_state:
    st.session_state.shared_data = None

if "dataset_name" not in st.session_state:
    st.session_state.dataset_name = None

st.markdown("""
<style>
.main {
    background-color: #faf9ff;
}
.hero {
    padding: 45px 30px;
    border-radius: 18px;
    background: linear-gradient(120deg, #eee7ff, #e2eaff);
    text-align: center;
}
.hero h1 {
    color: #56349b;
    font-size: 48px;
}
.hero p {
    color: #51466b;
    font-size: 18px;
}
.feature-card {
    background-color: #f1edff;
    padding: 22px;
    border-radius: 14px;
    min-height: 150px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>DataFlow</h1>
    <p>Analyze. Visualize. Grow.</p>
    <p>Your smart platform for data cleaning, analysis and business insights.</p>
</div>
""", unsafe_allow_html=True)


st.divider()
st.subheader("📂 Upload Your Dataset")

uploaded_file = st.file_uploader(
    "Upload CSV or Excel file",
    type=["csv", "xlsx"],
    key="home_dataset_uploader"
)

if uploaded_file is not None:
    try:
        file_data = BytesIO(uploaded_file.getvalue())

        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(file_data)
        else:
            df = pd.read_excel(file_data)

        st.session_state.shared_data = df
        st.session_state.dataset_name = uploaded_file.name

        st.success("Dataset uploaded successfully!")
        st.dataframe(df.head(10), use_container_width=True)

    except Exception as e:
        st.error(f"Unable to read file: {e}")

elif st.session_state.shared_data is not None:
    st.success(
        f"Dataset loaded: {st.session_state.dataset_name}"
    )
    st.dataframe(
        st.session_state.shared_data.head(10),
        use_container_width=True
    )

st.write("")
st.subheader("Welcome to DataFlow 👋")
st.write(
    "Transform raw data into meaningful information. "
    "Upload your datasets, explore patterns and make informed decisions."
)

st.divider()

st.subheader("Explore DataFlow Features")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
    <h3>🧹 Data Cleaning</h3>
    <p>Handle missing values and duplicate records.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
    <h3>📊 Dashboard</h3>
    <p>Create interactive charts and explore KPIs.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
    <h3>📈 Business Insights</h3>
    <p>Understand business performance through data.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")

col4, col5, col6 = st.columns(3)

with col4:
    st.markdown("""
    <div class="feature-card">
    <h3>💡 Recommendations</h3>
    <p>Discover strengths and areas to improve.</p>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown("""
    <div class="feature-card">
    <h3>🤖 Intelligent Analysis</h3>
    <p>Automatically analyse numerical data and patterns.</p>
    </div>
    """, unsafe_allow_html=True)

with col6:
    st.markdown("""
    <div class="feature-card">
    <h3>📁 Reports</h3>
    <p>Export your reports and analysis results.</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.subheader("How DataFlow Works")

st.write("""
1. Upload your CSV or Excel dataset.
2. Clean and prepare your data.
3. Explore it through interactive dashboards.
4. Generate business insights and recommendations.
5. Download your reports.
""")

st.caption("DataFlow | Smart Data Analytics Platform")
