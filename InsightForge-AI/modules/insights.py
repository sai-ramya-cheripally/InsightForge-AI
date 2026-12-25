import streamlit as st
import plotly.express as px


def run_insights(df):

    if df is None:
        st.warning("Upload a dataset first.")
        return

    st.subheader("🧠 Business Insights")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Rows", df.shape[0])
    c2.metric("Columns", df.shape[1])
    c3.metric("Missing", int(df.isnull().sum().sum()))
    c4.metric("Duplicates", int(df.duplicated().sum()))

    st.divider()

    st.subheader("📊 Statistical Summary")

    st.dataframe(
        df.describe(include="all"),
        use_container_width=True
    )

    numeric = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if numeric:

        st.divider()

        column = st.selectbox(
            "Select Numeric Column",
            numeric
        )

        c1, c2 = st.columns(2)

        with c1:

            st.metric(
                "Mean",
                round(df[column].mean(), 2)
            )

            st.metric(
                "Median",
                round(df[column].median(), 2)
            )

            st.metric(
                "Minimum",
                round(df[column].min(), 2)
            )

        with c2:

            st.metric(
                "Maximum",
                round(df[column].max(), 2)
            )

            st.metric(
                "Std Deviation",
                round(df[column].std(), 2)
            )

            st.metric(
                "Variance",
                round(df[column].var(), 2)
            )

        fig = px.histogram(
            df,
            x=column,
            nbins=30,
            title=f"{column} Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.divider()

        st.subheader("🔥 Correlation Matrix")

        corr = df[numeric].corr()

        fig = px.imshow(
            corr,
            text_auto=True,
            aspect="auto",
            color_continuous_scale="Blues"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    st.subheader("💡 AI Recommendations")

    if df.isnull().sum().sum() > 0:
        st.warning(
            "Some missing values are present. Clean the dataset before analysis."
        )
    else:
        st.success(
            "No missing values detected."
        )

    if df.duplicated().sum() > 0:
        st.warning(
            "Duplicate rows detected. Consider removing them."
        )
    else:
        st.success(
            "No duplicate rows detected."
        )

    st.info(
        "Visualize trends using the Dashboard module."
    )

    st.info(
        "Clean data generally produces more reliable machine learning models."
    )