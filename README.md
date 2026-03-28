# 🏦 Loan Approval Prediction

A machine learning web app that predicts whether a loan application will be **approved or rejected**, built with Python, scikit-learn, and Streamlit.

## 📸 Features

- Predicts loan approval based on applicant details
- Interactive web UI built with **Streamlit**
- Trained using **Random Forest** and **Decision Tree** classifiers
- Shows prediction confidence percentage

## 📁 Project Structure

```
loan_approval ML/
├── model.py          # Train & save the ML model
├── app.py            # Streamlit web application
├── loan_data.csv     # Dataset
├── requirements.txt  # Python dependencies
└── .gitignore
```

## 🚀 Getting Started

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Train the Machine Learning Model

```bash
python model.py
```

This parses the `loan_data.csv`, runs our Feature Engineering (EMI/DTI math), and generates the trained Random Forest model (`model.pkl`).

### 3. Run the Web App

```bash
streamlit run app.py
```

This launches the frontend interface in your browser. (The app will automatically calculate user inputs and apply strict business guardrails over the AI predictions!)

### 4. (Optional) Generate Report Graphics

If you need high-resolution charts for a project report:

```bash
python generate_plots.py
```

This will automatically create a `report_graphs` folder containing `.png` charts comparing Applicant Income to Loan Amounts.

---

## 🧠 Model Details

| Model | Notes |
|-------|-------|
| Decision Tree | `max_depth=6` |
| Random Forest | `100 estimators, max_depth=6` |

**Key features used:** Credit History, Engineered EMI-to-Income Ratio, Total Income, Loan Amount, Property Area, and more.

## 📦 System Requirements

- Python 3.8+
- pandas, numpy, scikit-learn, streamlit, matplotlib, seaborn
