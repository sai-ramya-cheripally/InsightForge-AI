# InsightForge AI
### AI-Powered Data Analytics and Intelligent Insight Generation Platform

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Application-FF4B4B?logo=streamlit)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![Google Gemini](https://img.shields.io/badge/Google-Gemini%20AI-8E75B2?logo=google)
![Development Status](https://img.shields.io/badge/Status-Active%20Development-brightgreen)

## Overview

**InsightForge AI** is an AI-powered data analytics platform designed to simplify dataset exploration, preprocessing, visualization, and insight generation.

The application enables users to upload CSV and Excel datasets, examine data characteristics, perform data cleaning, explore interactive dashboards, identify statistical and business insights, and interact with an AI-powered data consultant.

The platform combines Python-based data processing, interactive visualization, and Generative AI capabilities to transform raw datasets into meaningful information and support data-driven decision-making.

## Table of Contents

- Project Overview
- Problem Statement
- Key Features
- Application Workflow
- Technology Stack
- Project Architecture
- Project Structure
- Installation and Setup
- Environment Configuration
- Running the Application
- Future Enhancements
- Contributing
- Author

## Project Overview

Data analysis involves multiple stages, including data collection, preprocessing, exploratory data analysis, visualization, and interpretation.

InsightForge AI integrates these analytical activities into a single interactive application.

Users can upload datasets and access different analytical modules through an intuitive Streamlit interface.

The platform aims to make data analysis more accessible by combining traditional data analytics techniques with AI-assisted analytical capabilities.

## Problem Statement

Raw datasets frequently contain missing values, duplicate records, inconsistent data types, and patterns that are difficult to identify manually.

Furthermore, extracting meaningful business insights often requires familiarity with multiple data analysis and visualization tools.

InsightForge AI addresses these challenges by providing an integrated environment for dataset exploration, data cleaning, visualization, statistical analysis, and AI-assisted consultation.

## Key Features

### 1. Dataset Upload

- Supports CSV and Excel file uploads.
- Reads uploaded datasets using Pandas.
- Maintains uploaded dataset information during application interactions.
- Provides an initial overview of the uploaded data.

### 2. Dataset Overview

Provides an overview of dataset characteristics through key metrics:

- Total number of records.
- Total number of columns.
- Missing value count.
- Duplicate record count.

### 3. Data Cleaning

Provides a dedicated module for improving dataset quality.

Designed to support:

- Missing value handling.
- Duplicate record management.
- Data type handling.
- Dataset preprocessing.

### 4. Interactive Dashboard

Provides an interactive visualization environment for exploring datasets through graphical representations and analytical charts.

Plotly is used to create interactive visualizations.

### 5. Business Insights

Provides statistical exploration and analytical capabilities to help users understand dataset patterns and identify potentially meaningful business insights.

### 6. AI Consultant

Integrates Google's Gemini AI through the Google Gen AI Python SDK.

The AI Consultant enables users to interact with an AI assistant, ask questions about their datasets, and obtain AI-assisted explanations and analytical guidance.

### 7. Report Generation

Includes a report-generation module designed to help users organize and prepare analytical results for reporting and sharing.

## Application Workflow

The application follows a structured analytical workflow:

1. **Dataset Upload:** Users upload CSV or Excel datasets.
2. **Data Processing:** Pandas reads and processes the uploaded data.
3. **Dataset Overview:** The application displays essential dataset statistics.
4. **Data Cleaning:** Users access preprocessing capabilities to improve data quality.
5. **Data Visualization:** Interactive dashboards help users explore data patterns.
6. **Insight Generation:** Statistical and business insights support data interpretation.
7. **AI Consultation:** Users interact with the Gemini-powered AI Consultant.
8. **Report Generation:** Analytical results can be organized through the reporting module.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application development |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Plotly | Interactive data visualization |
| Google Gemini API | AI-powered consultation |
| Google Gen AI SDK | Gemini API integration |
| CSS | Application styling |
| Git | Version control |
| GitHub | Source code management and project hosting |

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
├── .gitignore
│
└── .env
```

**Note:** The `.env` file is used for local environment configuration and must not be committed to the public repository.

## Installation and Setup

Follow the instructions below to set up and run InsightForge AI locally.

### Prerequisites

- Python 3.10 or later.
- Git.
- Google Gemini API key for AI Consultant functionality.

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

Create a `.env` file in the project root directory and configure the Gemini API key.

Refer to the Environment Configuration section.

### Step 7: Run the Application

```bash
python -m streamlit run app.py
```

Open the following address in your browser:

```text
http://localhost:8501
```

## Environment Configuration

InsightForge AI uses a Google Gemini API key to enable AI Consultant functionality.

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_api_key_here
