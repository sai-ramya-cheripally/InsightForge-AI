"""
InsightForge AI - Main Application

Purpose:
This is the main entry point of the InsightForge AI application.

Workflow:
1. Configure the Streamlit page.
2. Load custom CSS.
3. Initialize session state.
4. Display the sidebar navigation.
5. Allow users to upload CSV and Excel datasets.
6. Display dataset statistics.
7. Navigate between Data Cleaning, Dashboard,
   Business Insights, and AI Consultant modules.
8. Save analysis history.
"""

# ==========================================
# IMPORT REQUIRED LIBRARIES
# ==========================================

import streamlit as st
import pandas as pd

from pathlib import Path
from datetime import datetime

# Import application modules
from modules.storage import load_analyses, save_analyses
from modules.reports import run_reports
from modules.cleaning import run_cleaning
from modules.dashboard import run_dashboard
from modules.insights import run_insights
from modules.ai_consultant import run_ai_consultant


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="InsightForge AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# LOAD CUSTOM CSS
# ==========================================

def load_css():

    # Locate the CSS file
    css = Path("assets/style.css")

    # Apply styling if the file exists
    if css.exists():

        with open(css, encoding="utf-8") as f:

            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )


# Load application styling
load_css()


# ==========================================
# SESSION STATE INITIALIZATION
# ==========================================

# Store the current page
if "page" not in st.session_state:
    st.session_state.page = "home"


# Store uploaded dataset
if "df" not in st.session_state:
    st.session_state.df = None


# Store uploaded filename
if "filename" not in st.session_state:
    st.session_state.filename = ""


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("# 🚀 InsightForge AI")

    st.caption("AI-Powered Data Analytics")

    st.divider()

    # Previous Analysis
    st.button(
        "📁 Previous Analysis",
        use_container_width=True
    )

    # Save Analysis
    if st.button(
        "💾 Save Analysis",
        use_container_width=True
    ):

        # Check whether a dataset is uploaded
        if st.session_state.df is None:

            st.warning("Upload a dataset first.")

        else:

            # Retrieve previously saved analyses
            analyses = load_analyses()

            # Create a record for the current analysis
            analyses.append({
                "dataset": st.session_state.filename,
                "rows": int(st.session_state.df.shape[0]),
                "columns": int(st.session_state.df.shape[1]),
                "saved_at": datetime.now().strftime(
                    "%d-%m-%Y %H:%M"
                )
            })

            # Save analysis history
            save_analyses(analyses)

            st.success(
                "✅ Analysis saved successfully!"
            )

    # Favorites
    st.button(
        "⭐ Favorites",
        use_container_width=True
    )

    st.divider()

    # Settings
    st.button(
        "⚙ Settings",
        use_container_width=True
    )

    # Theme
    st.button(
        "🌙 Theme",
        use_container_width=True
    )

    # About
    st.button(
        "ℹ About",
        use_container_width=True
    )

    st.divider()

    st.caption("Version 1.0")


# ==========================================
# HOME PAGE
# ==========================================

if st.session_state.page == "home":

    # Hero section
    st.markdown(
        """
        <div class="hero">
            <h1>🚀 InsightForge AI</h1>
            <p>Transform Raw Data into Smart Decisions</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Create two-column layout
    left, right = st.columns(
        [2, 1],
        gap="large"
    )


    # ======================================
    # DATASET UPLOAD
    # ======================================

    with left:

        st.markdown("### 📂 Upload Dataset")

        uploaded_file = st.file_uploader(
            "Choose CSV or Excel File",
            type=["csv", "xlsx"],
            label_visibility="collapsed"
        )

        # Process uploaded dataset
        if uploaded_file:

            try:

                # Read CSV file
                if uploaded_file.name.endswith(".csv"):

                    df = pd.read_csv(uploaded_file)

                # Read Excel file
                else:

                    df = pd.read_excel(uploaded_file)

                # Store dataset in session state
                st.session_state.df = df

                # Store filename
                st.session_state.filename = uploaded_file.name

                st.success(
                    f"✅ {uploaded_file.name} uploaded successfully"
                )

            except Exception as e:

                st.error(
                    f"Error while uploading dataset: {e}"
                )


    # ======================================
    # DATASET SUMMARY
    # ======================================

    with right:

        st.markdown("### 📊 Dataset")


    # Display dataset statistics
    if st.session_state.df is not None:

        df = st.session_state.df

        st.metric(
            "Rows",
            f"{df.shape[0]:,}"
        )

        st.metric(
            "Columns",
            df.shape[1]
        )

        st.metric(
            "Missing",
            int(df.isnull().sum().sum())
        )

        st.metric(
            "Duplicates",
            int(df.duplicated().sum())
        )

        st.divider()

        # Module selection
        st.subheader("🚀 Choose Your Module")

        col1, col2 = st.columns(2)


        # ==================================
        # LEFT MODULE COLUMN
        # ==================================

        with col1:

            # Data Cleaning
            if st.button(
                "🧹 Data Cleaning",
                use_container_width=True
            ):

                st.session_state.page = "cleaning"

                st.rerun()


            # Business Insights
            if st.button(
                "🧠 Business Insights",
                use_container_width=True
            ):

                st.session_state.page = "insights"

                st.rerun()


        # ==================================
        # RIGHT MODULE COLUMN
        # ==================================

        with col2:

            # Interactive Dashboard
            if st.button(
                "📊 Dashboard",
                use_container_width=True
            ):

                st.session_state.page = "dashboard"

                st.rerun()


            # AI Consultant
            if st.button(
                "🤖 AI Consultant",
                use_container_width=True
            ):

                st.session_state.page = "ai"

                st.rerun()

    else:

        st.info("No dataset uploaded.")


# ==========================================
# DATA CLEANING MODULE
# ==========================================

elif st.session_state.page == "cleaning":

    st.title("🧹 Data Cleaning")

    if st.button("⬅ Back to Home"):

        st.session_state.page = "home"

        st.rerun()

    st.divider()

    run_cleaning(st.session_state.df)


# ==========================================
# INTERACTIVE DASHBOARD MODULE
# ==========================================

elif st.session_state.page == "dashboard":

    st.title("📊 Interactive Dashboard")

    if st.button("⬅ Back to Home"):

        st.session_state.page = "home"

        st.rerun()

    st.divider()

    run_dashboard(st.session_state.df)


# ==========================================
# BUSINESS INSIGHTS MODULE
# ==========================================

elif st.session_state.page == "insights":

    st.title("🧠 Business Insights")

    if st.button("⬅ Back to Home"):

        st.session_state.page = "home"

        st.rerun()

    st.divider()

    run_insights(st.session_state.df)


# ==========================================
# AI CONSULTANT MODULE
# ==========================================

elif st.session_state.page == "ai":

    st.title("🤖 AI Consultant")

    if st.button("⬅ Back to Home"):

        st.session_state.page = "home"

        st.rerun()

    st.divider()

    run_ai_consultant(st.session_state.df)


# ==========================================
# REPORT GENERATOR MODULE
# ==========================================

elif st.session_state.page == "reports":

    st.title("📄 Report Generator")

    if st.button("⬅ Back to Home"):

        st.session_state.page = "home"

        st.rerun()

    st.divider()

    run_reports(st.session_state.df)
