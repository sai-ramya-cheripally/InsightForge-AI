# InsightForge AI
### AI-Powered Data Analytics and Intelligent Insight Generation Platform

**Live Application:** https://insightforge-ai-ph8x6avvupszv57mqe7b9y.streamlit.app/

## Overview

InsightForge AI is an AI-powered data analytics platform designed to simplify dataset exploration, preprocessing, visualization, and insight generation.

The application enables users to upload CSV and Excel datasets, examine data characteristics, perform data cleaning, explore interactive dashboards, identify statistical and business insights, and interact with an AI-powered data consultant.

By combining Python-based data processing, interactive visualization, and Generative AI capabilities, InsightForge AI transforms raw datasets into meaningful information and supports data-driven decision-making.

## Problem Statement

Raw datasets frequently contain missing values, duplicate records, inconsistent data types, and patterns that are difficult to identify manually.

Extracting meaningful business insights also requires familiarity with multiple data analysis and visualization tools.

InsightForge AI addresses these challenges by providing an integrated environment for dataset exploration, data cleaning, visualization, statistical analysis, and AI-assisted consultation.

## Key Features

### 1. Dataset Upload
- Supports CSV and Excel file uploads.
- Reads uploaded datasets using Pandas.
- Provides an initial overview of uploaded data.

### 2. Dataset Overview
Displays essential dataset characteristics, including:
- Total records.
- Total columns.
- Missing values.
- Duplicate records.

### 3. Data Cleaning
Provides data preprocessing capabilities, including:
- Missing value handling.
- Duplicate record management.
- Data type handling.
- Dataset preprocessing.

### 4. Interactive Dashboard
- Interactive data visualizations.
- Graphical exploration of dataset patterns.
- Plotly-powered charts.

### 5. Business Insights
- Statistical exploration.
- Analytical summaries.
- Identification of meaningful dataset patterns.
- Business-oriented insights.

### 6. AI Consultant
Integrates Google's Gemini AI through the Google Gen AI SDK.

Users can interact with an AI assistant, ask questions about their datasets, and obtain AI-assisted explanations and analytical guidance.

### 7. Report Generation
Includes a reporting module to organize analytical results for reporting and sharing.

## Application Workflow

1. Dataset Upload – Upload CSV or Excel datasets.
2. Data Processing – Read and process data using Pandas.
3. Dataset Overview – Examine essential dataset statistics.
4. Data Cleaning – Handle data quality issues.
5. Data Visualization – Explore patterns through interactive dashboards.
6. Insight Generation – Examine statistical and business insights.
7. AI Consultation – Interact with the Gemini-powered AI Consultant.
8. Report Generation – Organize analytical results for reporting.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Plotly | Interactive data visualization |
| Google Gemini API | AI-powered consultation |
| Google Gen AI SDK | Gemini API integration |
| CSS | Application styling |
| Git | Version control |
| GitHub | Source code management |
| Streamlit Community Cloud | Application deployment |

## Project Architecture

InsightForge AI follows a modular application architecture that separates application navigation, data processing, visualization, and AI-related functionality.

### Core Components

**app.py**
- Main application entry point.
- Streamlit page configuration.
- Dataset upload and overview.
- Sidebar navigation.
- Application module routing.

**modules/**
- Contains individual application components.
- Separates functional features into reusable Python modules.
- Supports modular development and maintainability.

**assets/**
- Stores custom CSS files.
- Contains application styling resources.

**data/**
- Directory for project-related datasets and data resources.

## Project Structure

```text
InsightForge-AI/
│
├── app.py
│
├── assets/
│   └── style.css
│
├── modules/
│   ├── storage.py
│   ├── reports.py
│   ├── cleaning.py
│   ├── dashboard.py
│   ├── insights.py
│   └── ai_consultant.py
│
├── data/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

Follow these instructions to run InsightForge AI locally.

### Prerequisites

- Python 3.10 or later.
- Git.
- Google Gemini API key for AI Consultant functionality.

### 1. Clone the Repository

```bash
git clone https://github.com/sai-ramya-cheripally/InsightForge-AI.git
```

### 2. Navigate to the Project Directory

```bash
cd InsightForge-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit your actual API key or `.env` file to GitHub.

### 7. Run the Application

```bash
python -m streamlit run app.py
```

Open the local application:

```text
http://localhost:8501
```

## Deployment

InsightForge AI is deployed using Streamlit Community Cloud.

**Live Application:** https://insightforge-ai-ph8x6avvupszv57mqe7b9y.streamlit.app/

The application is connected to the GitHub repository and deployed from the `main` branch using `app.py` as the main application file.

For deployment, the Gemini API key is configured securely through Streamlit Cloud Secrets.

## Future Enhancements

Potential improvements include:

- Advanced exploratory data analysis.
- Additional data visualization options.
- Enhanced AI-assisted analytical capabilities.
- Expanded reporting functionality.
- Additional dataset preprocessing options.

## Author

**Sai Ramya Cheripally**

B.Tech – Computer Science and Engineering (Data Science)

GitHub: https://github.com/sai-ramya-cheripally

---

*InsightForge AI demonstrates the integration of data analytics, interactive visualization, and Generative AI in a unified application.*
