import streamlit as st


def run_reports(df):

    st.title("📄 Report Generator")

    if df is None:
        st.warning("Please upload a dataset first.")
        return

    st.success("Dataset Loaded Successfully ✅")

    st.divider()

    st.subheader("📊 Dataset Overview")

    c1, c2 = st.columns(4)

    c1.metric("Rows", df.shape[0])
    c2.metric("Columns", df.shape[1])
    c3.metric("Missing", int(df.isnull().sum().sum()))
    c4.metric("Duplicates", int(df.duplicated().sum()))

    st.divider()

    st.subheader("📑 Dataset Summary")

    st.dataframe(
        df.describe(include="all"),
        use_container_width=True
    )

    st.divider()

    st.subheader("📌 Column Names")

    st.write(df.columns.tolist())

    st.divider()

    csv = df.to_csv(index=False).encode()

    st.download_button(
        "⬇ Download Cleaned Dataset",
        csv,
        "cleaned_dataset.csv",
        "text/csv",
        use_container_width=True
    )