# 🤖 AI Data Analyst Agent

An AI-powered data analytics application built using **Python, Streamlit, Pandas, Plotly, and Google Gemini**. It allows users to upload datasets, explore data, ask questions in natural language, generate visualizations, discover business insights, predict customer churn, and generate customer retention recommendations.

## 🚀 Key Features

### 1. Dataset Upload & Profiling
- Upload CSV and Excel datasets.
- View dataset dimensions, column information, and data types.
- Identify missing values and duplicate records.
- Generate statistical summaries.
- Explore numerical and categorical columns.

### 2. AI-Powered Natural Language Analysis
- Ask questions about uploaded datasets using everyday language.
- Use Google Gemini to interpret questions and generate structured analysis plans.
- Execute validated analysis operations using Pandas.
- Display analysis results in an understandable format.

### 3. Automatic Data Visualization
- Generate interactive Plotly charts based on analysis results.
- Support bar charts, pie charts, histograms, and correlation heatmaps.
- Explore data through interactive visualizations.

### 4. AI-Generated Business Insights
- Generate business findings from verified analytical results.
- Identify patterns and trends in datasets.
- Provide actionable business recommendations.

### 5. Customer Churn Analysis
- Analyze churn rates across different contract types.
- Compare month-to-month, one-year, and two-year customers.
- Visualize customer churn patterns.

### 6. Machine Learning-Based Churn Prediction
- Train a Logistic Regression classification pipeline.
- Predict customer churn probabilities.
- Classify customers into Low, Medium, and High risk categories.
- Display model evaluation metrics and confusion matrix.
- Generate downloadable customer risk reports.

### 7. Customer Segmentation
- Apply K-Means clustering to group customers.
- Analyze customer tenure, monthly charges, and total charges.
- Calculate the silhouette score.
- Visualize customer segments and compare their characteristics.

### 8. Advanced Customer Analysis
- Combine customer segmentation and churn-risk predictions.
- Compare churn risk across customer segments.
- Identify customer groups requiring retention attention.
- Generate segment-level business summaries.

### 9. AI-Powered Retention Recommendations
- Generate customer retention recommendations using Google Gemini.
- Prioritize customer segments with higher predicted churn risk.
- Provide business-oriented retention strategies based on analytical results.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Data Analysis | Pandas, NumPy |
| Visualization | Plotly |
| Machine Learning | Scikit-learn |
| AI Integration | Google Gemini API |
| Data Processing | SciPy |
| Environment Management | Python Virtual Environment |
| Version Control | Git and GitHub |

## 🏗️ Project Architecture

```text
AI Data Analyst Agent
│
├── app.py
│
├── src/
│   ├── analyst_agent.py
│   ├── analysis_engine.py
│   ├── business_insights.py
│   ├── chart_generator.py
│   ├── churn_analysis.py
│   ├── churn_prediction.py
│   ├── customer_segmentation.py
│   ├── data_loader.py
│   ├── data_profiler.py
│   ├── question_answering.py
│   └── recommendation_engine.py
│
├── data/
├── models/
├── reports/
│
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-data-analyst-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.8-flash
```

Replace the placeholder with your own API key. Never upload `.env` to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Dataset Used

The project was tested using the **Telco Customer Churn Dataset**.

- Total Records: 7,043
- Total Features: 21
- Target Variable: `Churn`

The dataset supports customer churn analysis, machine learning-based risk prediction, and customer segmentation.

## 📈 Machine Learning

The application uses two machine learning techniques:

**Logistic Regression**
- Customer churn classification.
- Churn probability estimation.
- Risk categorization.

**K-Means Clustering**
- Customer segmentation.
- Identification of customer groups based on tenure and spending behavior.

Model performance is evaluated using metrics such as accuracy, precision, recall, F1-score, ROC-AUC, and silhouette score.

## 🔐 Security and Limitations

- API credentials are stored in environment variables.
- Gemini is used to interpret questions and generate business insights.
- Analytical calculations are executed using validated Python operations rather than arbitrary AI-generated code.
- Model predictions are estimates, not confirmed customer behavior.
- Risk thresholds and retention recommendations require business validation before real-world deployment.

## 🎯 Project Objective

The objective of this project is to combine traditional data analytics, machine learning, and generative AI into a single application that simplifies data exploration and helps users derive meaningful business insights without requiring extensive programming knowledge.

## 👨‍💻 Author

Developed as a practical project demonstrating skills in Python programming, data analytics, machine learning, data visualization, and generative AI integration.
