import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def run_ai_consultant(df):

    if df is None:
        st.warning("Please upload a dataset first.")
        return

    st.title("🤖 AI Consultant")

    st.info(
        "Ask anything about your uploaded dataset."
    )

    question = st.text_area(
        "Your Question",
        placeholder="Example: Summarize this dataset and suggest preprocessing steps."
    )

    if st.button(
        "✨ Ask Gemini",
        use_container_width=True
    ):

        if not question.strip():
            st.warning("Please enter a question.")
            return

        dataset_info = f"""
Rows: {df.shape[0]}
Columns: {df.shape[1]}

Column Names:
{list(df.columns)}

Data Types:
{df.dtypes.to_string()}

Missing Values:
{df.isnull().sum().to_string()}

Statistical Summary:
{df.describe(include='all').to_string()}

Sample Data:
{df.head().to_string()}
"""

        prompt = f"""
You are an expert Data Analyst.

Use ONLY the following dataset information to answer the user's question.

{dataset_info}

User Question:
{question}

Provide:
- Clear explanation
- Business insights (if applicable)
- Recommendations
"""

        try:

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            st.success("✅ AI Response")

            st.write(response.text)

        except Exception as e:

            st.error(f"Gemini Error:\n{e}")

    st.divider()

    st.subheader("⚡ Quick Actions")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("📊 Dataset Summary"):
            st.dataframe(
                df.describe(include="all"),
                use_container_width=True
            )

        if st.button("📌 Column Names"):
            st.write(df.columns.tolist())

    with col2:

        if st.button("❗ Missing Values"):
            st.write(df.isnull().sum())

        if st.button("📄 Preview Dataset"):
            st.dataframe(
                df.head(),
                use_container_width=True
            )