import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create an output directory for the graphs
if not os.path.exists("report_graphs"):
    os.makedirs("report_graphs")

# Load the dataset
df = pd.read_csv("loan_data.csv")

# Set the visual style
sns.set_theme(style="whitegrid")

# ---------------------------------------------------------
# 1. Histogram: Distribution of Applicant Income
# ---------------------------------------------------------
plt.figure(figsize=(10, 6))
sns.histplot(df['ApplicantIncome'].dropna(), bins=30, kde=True, color='blue')
plt.title('Histogram: Distribution of Applicant Income', fontsize=14, fontweight='bold')
plt.xlabel('Applicant Income (₹)', fontsize=12)
plt.ylabel('Frequency (Number of Applicants)', fontsize=12)

# Save the plot
plt.savefig("report_graphs/income_histogram.png", dpi=300, bbox_inches='tight')
print("✅ Saved Graph 1: report_graphs/income_histogram.png")
plt.close()

# ---------------------------------------------------------
# 2. Scatter Plot: Income vs. Loan Amount
# ---------------------------------------------------------
plt.figure(figsize=(10, 6))
# Using scatterplot to show the relationship between Income and requested Loan Amount
sns.scatterplot(
    data=df, 
    x='ApplicantIncome', 
    y='LoanAmount', 
    hue='Loan_Status' if 'Loan_Status' in df.columns else None,
    alpha=0.7, 
    palette='Set1' if 'Loan_Status' in df.columns else None
)

plt.title('Scatter Plot: Applicant Income vs Loan Amount', fontsize=14, fontweight='bold')
plt.xlabel('Applicant Income (₹)', fontsize=12)
plt.ylabel('Loan Amount (₹ thousands)', fontsize=12)

# Save the plot
plt.savefig("report_graphs/income_vs_loan.png", dpi=300, bbox_inches='tight')
print("✅ Saved Graph 2: report_graphs/income_vs_loan.png")
plt.close()

print("\n🎉 All graphs have been successfully generated in the 'report_graphs/' folder!")
