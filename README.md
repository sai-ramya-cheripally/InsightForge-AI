# 🚀 InsightForge AI
### AI-Powered Data Analytics & Intelligent Insight Generation Platform

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Application-FF4B4B?logo=streamlit)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![Gemini](https://img.shields.io/badge/Google-Gemini%20AI-8E75B2?logo=google)
![Status](https://img.shields.io/badge/Status-Active%20Development-brightgreen)

**InsightForge AI** is an AI-powered data analytics platform designed to simplify the process of exploring, cleaning, visualizing, and understanding datasets.

The application allows users to upload CSV and Excel files, examine dataset characteristics, perform data cleaning, explore interactive dashboards, discover statistical and business insights, and interact with an AI-powered data consultant.

The goal is to transform raw datasets into meaningful information and support better data-driven decision-making.

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Problem Statement](#-problem-statement)
- [Key Features](#-key-features)
- [Application Workflow](#-application-workflow)
- [Technology Stack](#-technology-stack)
- [Project Architecture](#-project-architecture)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [Environment Configuration](#-environment-configuration)
- [Running the Application](#-running-the-application)
- [Future Enhancements](#-future-enhancements)
- [Contributing](#-contributing)

---

## 📖 Project Overview

Data analysis often involves multiple steps, including data collection, preprocessing, exploratory data analysis, visualization, and interpretation.

InsightForge AI brings these activities together in a single interactive application.

Users can upload their datasets and access different analytical modules through an intuitive dashboard.

The platform combines Python-based data processing with interactive visualization and Generative AI capabilities to make data analysis more accessible.

## 🎯 Problem Statement

Raw datasets frequently contain missing values, duplicate records, inconsistent data types, and patterns that are difficult to identify manually.

Additionally, generating meaningful business insights often requires technical knowledge of data analysis and visualization tools.

InsightForge AI addresses these challenges by providing an integrated environment for dataset exploration, cleaning, visualization, and AI-assisted analysis.

## ✨ Key Features

### 1. 📂 Dataset Upload

- Upload CSV and Excel datasets.
- Read uploaded files using Pandas.
- Maintain the uploaded dataset during application interactions.
- Display an initial dataset overview.

### 2. 📊 Dataset Overview

Provides an initial understanding of the uploaded dataset through important metrics:

- Total number of rows.
- Total number of columns.
- Missing value count.
- Duplicate record count.

### 3. 🧹 Data Cleaning

Provides a dedicated module for working with dataset quality.

Designed to support:
- Missing value handling.
- Duplicate record management.
- Data type handling.
- Dataset preprocessing.

### 4. 📈 Interactive Dashboard

Provides a visualization environment for exploring datasets through interactive charts and graphical representations.

Plotly is used for interactive data visualization.

### 5. 🧠 Business Insights

A dedicated module for statistical exploration and understanding patterns within datasets.

The objective is to help users interpret data and identify potentially useful business insights.

### 6. 🤖 AI Consultant

Integrates Google's Gemini AI through the Google Gen AI Python SDK.

The AI Consultant is designed to allow users to interact with an AI assistant about their uploaded datasets and obtain AI-assisted explanations and analytical guidance.

### 7. 📄 Report Generation

The project includes a report-generation module intended to help users prepare and share analytical results.

---

## 🔄 Application Workflow

The application follows this general workflow:

1. **Upload Dataset:** The user uploads a CSV or Excel file.
2. **Dataset Processing:** Pandas reads the uploaded dataset.
3. **Dataset Overview:** The application displays important dataset metrics.
4. **Data Cleaning:** Users access the cleaning module to work on data quality.
5. **Data Visualization:** Users explore the dataset through interactive dashboards.
6. **Insight Generation:** Statistical and business insights are explored.
7. **AI Consultation:** Users interact with the Gemini-powered AI Consultant.
8. **Reporting:** Analytical results can be prepared through the report module.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Plotly | Interactive visualizations |
| Google Gemini API | AI-powered consultation |
| Google Gen AI SDK | Gemini API integration |
| CSS | Application styling |
| Git & GitHub | Version control and project hosting |

---

## 🏗️ Project Architecture

The project follows a modular architecture to separate application navigation, data processing, visualization, and AI-related functionality.

### Main Components

**app.py**
- Application entry point.
- Streamlit page configuration.
- Dataset upload and overview.
- Sidebar navigation.
- Module routing.

**modules/**
- Contains individual functional components.
- Separates application features into reusable Python modules.

**assets/**
- Contains custom CSS and application styling resources.

**data/**
- Directory for project-related datasets and data resources.

---

## 📁 Project Structure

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
├── .gitignore
│
└── .env
```

**Note:** `.env` is used for local environment configuration and must not be committed to the public repository.

---

## ⚙️ Installation and Setup

Follow these steps to run InsightForge AI locally.

### Prerequisites

- Python 3.10 or later.
- Git.
- A Google Gemini API key for AI Consultant functionality.

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/InsightForge-AI.git
```

### Step 2: Navigate to the Project Directory

```bash
cd InsightForge-AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure Environment Variables

Create a `.env` file in the project root directory and configure your Gemini API key.

### Step 7: Run the Application

```bash
python -m streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

---

## 🔐 Environment Configuration

InsightForge AI uses a Gemini API key for its AI Consultant functionality.

Store the API key in your local environment configuration.

Example:

```env
GEMINI_API_KEY=your_api_key_here
```

**Security Guidelines:**

- Never upload `.env` to GitHub.
- Never expose API keys in source code.
- Use environment variables or deployment secrets to configure credentials.
- Do not share private credentials in screenshots or documentation.

---

## 🚀 Future Enhancements

The project can be extended with the following capabilities:

- Advanced exploratory data analysis.
- Automated outlier detection.
- More advanced statistical analysis.
- Predictive analytics and machine learning integration.
- Enhanced AI-generated business recommendations.
- Downloadable analytical reports.
- Saved analysis history.
- User preferences and dashboard customization.
- Cloud deployment and improved scalability.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

If you would like to contribute:

1. Fork the repository.
2. Create a new feature branch.
3. Implement your changes.
4. Commit your changes.
5. Submit a pull request.

---

## 👩‍💻 Author

**Sai Ramya**

Computer Science and Engineering (Data Science)

Interested in Data Engineering, Data Analytics, Python, and AI-powered applications.

---

## ⭐ Support

If you find this project interesting, consider giving the repository a ⭐ on GitHub.

**InsightForge AI — Transforming Raw Data into Smart Decisions.**
