import streamlit as st
import pandas as pd


def run_cleaning(df):

    if df is None:
        st.warning("Upload a dataset first.")
        return

    st.subheader("🧹 Data Cleaning")

    data = df.copy()

    col1, col2 = st.columns(2)

    with col1:
        remove_duplicates = st.checkbox("Remove Duplicates")
        drop_missing = st.checkbox("Drop Missing Values")
        lowercase = st.checkbox("Lowercase Column Names")

    with col2:
        fill_missing = st.checkbox("Fill Missing Values")
        trim_spaces = st.checkbox("Trim Column Names")

    drop_columns = st.multiselect(
        "Drop Columns",
        data.columns.tolist()
    )

    st.divider()

    if st.button(
        "✨ Clean Dataset",
        use_container_width=True
    ):

        # Remove duplicate rows
        if remove_duplicates:
            data.drop_duplicates(inplace=True)

        # Remove rows containing missing values
        if drop_missing:
            data.dropna(inplace=True)

        # Fill missing values
        if fill_missing:

            for col in data.columns:

                # Numeric columns → Fill with Mean
                if pd.api.types.is_numeric_dtype(data[col]):

                    data[col] = data[col].fillna(
                        data[col].mean()
                    )

                # Text columns → Fill with Mode
                else:

                    mode = data[col].mode()

                    if not mode.empty:
                        data[col] = data[col].fillna(
                            mode.iloc[0]
                        )

        # Convert column names to lowercase
        if lowercase:

            data.columns = [
                c.lower()
                for c in data.columns
            ]

        # Remove extra spaces in column names
        if trim_spaces:

            data.columns = [
                c.strip()
                for c in data.columns
            ]

        # Drop selected columns
        if drop_columns:

            data.drop(
                columns=drop_columns,
                inplace=True
            )

        st.success("✅ Dataset cleaned successfully!")

        st.divider()

        st.subheader("📊 Cleaned Dataset")

        st.dataframe(
            data,
            use_container_width=True
        )

        st.divider()

        st.subheader("📈 Dataset Summary")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Rows", data.shape[0])
        c2.metric("Columns", data.shape[1])
        c3.metric(
            "Missing",
            int(data.isnull().sum().sum())
        )
        c4.metric(
            "Duplicates",
            int(data.duplicated().sum())
        )

        st.divider()

        csv = data.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇ Download Cleaned Dataset",
            data=csv,
            file_name="cleaned_dataset.csv",
            mime="text/csv",
            use_container_width=True
        )

        # Save cleaned dataframe for other modules
        st.session_state.df = data