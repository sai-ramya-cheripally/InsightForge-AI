import streamlit as st
import plotly.express as px


def run_dashboard(df):

    if df is None:
        st.warning("Upload a dataset first.")
        return

    st.subheader("📊 Interactive Dashboard")

    numeric = df.select_dtypes(include="number").columns.tolist()
    categorical = df.select_dtypes(exclude="number").columns.tolist()

    if not numeric:
        st.warning("No numeric columns found.")
        return

    chart = st.selectbox(
        "Chart Type",
        [
            "Bar Chart",
            "Line Chart",
            "Scatter Plot",
            "Histogram",
            "Box Plot",
            "Pie Chart",
            "Correlation Heatmap"
        ]
    )

    st.divider()

    # --------------------------
    # Bar Chart
    # --------------------------

    if chart == "Bar Chart":

        x = st.selectbox("Category", df.columns)
        y = st.selectbox("Value", numeric)

        fig = px.bar(
            df,
            x=x,
            y=y,
            color=x
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # --------------------------
    # Line Chart
    # --------------------------

    elif chart == "Line Chart":

        x = st.selectbox("X Axis", df.columns)
        y = st.selectbox("Y Axis", numeric)

        fig = px.line(
            df,
            x=x,
            y=y,
            markers=True
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # --------------------------
    # Scatter Plot
    # --------------------------

    elif chart == "Scatter Plot":

        x = st.selectbox("X Axis", numeric)
        y = st.selectbox("Y Axis", numeric)

        color = None

        if categorical:
            color = st.selectbox(
                "Color",
                categorical
            )

        fig = px.scatter(
            df,
            x=x,
            y=y,
            color=color
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # --------------------------
    # Histogram
    # --------------------------

    elif chart == "Histogram":

        column = st.selectbox(
            "Column",
            numeric
        )

        fig = px.histogram(
            df,
            x=column,
            nbins=30
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # --------------------------
    # Box Plot
    # --------------------------

    elif chart == "Box Plot":

        y = st.selectbox(
            "Column",
            numeric
        )

        fig = px.box(
            df,
            y=y
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # --------------------------
    # Pie Chart
    # --------------------------

    elif chart == "Pie Chart":

        if not categorical:
            st.warning("No categorical columns available.")
            return

        names = st.selectbox(
            "Category",
            categorical
        )

        fig = px.pie(
            df,
            names=names
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # --------------------------
    # Heatmap
    # --------------------------

    else:

        corr = df[numeric].corr()

        fig = px.imshow(
            corr,
            text_auto=True,
            color_continuous_scale="Blues",
            aspect="auto"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )