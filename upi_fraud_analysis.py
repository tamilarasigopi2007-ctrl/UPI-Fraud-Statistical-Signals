
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Sample UPI transaction data
data = {
    "Transaction_ID": range(1, 11),
    "Amount": [500, 1200, 800, 50000, 700, 1500, 45000, 900, 1000, 600],
    "Transaction_Type": [
        "Normal", "Normal", "Normal", "High",
        "Normal", "Normal", "High", "Normal",
        "Normal", "Normal"
    ]
}

df = pd.DataFrame(data)

print("UPI FRAUD STATISTICAL SIGNALS")
print("-----------------------------")

print("\nTransaction Data:")
print(df)

print("\nStatistical Analysis:")
print(df["Amount"].describe())

# Calculate average transaction amount
average = df["Amount"].mean()
print("\nAverage Amount:", average)

# Identify unusually high amounts using IQR
Q1 = df["Amount"].quantile(0.25)
Q3 = df["Amount"].quantile(0.75)
IQR = Q3 - Q1

upper_limit = Q3 + 1.5 * IQR

print("\nUpper Limit:", upper_limit)

df["Suspicious_Signal"] = df["Amount"] > upper_limit

print("\nSuspicious Transaction Signals:")
print(df[df["Suspicious_Signal"] == True])

# Create chart
plt.figure(figsize=(8, 5))
plt.bar(df["Transaction_ID"], df["Amount"])
plt.xlabel("Transaction ID")
plt.ylabel("Transaction Amount")
plt.title("UPI Transaction Amount Analysis")
plt.show()

print("\nAnalysis Completed Successfully!")
suspicious_count = df["Suspicious_Signal"].sum()
# Suspicious Transaction Percentage
suspicious_percentage = (suspicious_count / len(df)) * 100

print("\nSuspicious Transaction Percentage:",
      suspicious_percentage, "%")
print("\nTotal Suspicious Transactions:", suspicious_count)
# Data Quality Check
print("\nData Quality Check:")
print("Missing Values:")
print(df.isnull().sum())

print("\nDuplicate Transactions:")
print(df.duplicated().sum())

print("\nTotal Transactions:", len(df))
# Suspicious Transaction Amount Graph

suspicious_data = df[df["Suspicious_Signal"] == True]

plt.bar(
    suspicious_data["Transaction_ID"].astype(str),
    suspicious_data["Amount"]
)

plt.title("Suspicious Transaction Amounts")
plt.xlabel("Transaction ID")
plt.ylabel("Transaction Amount")
plt.show() 
# Save Fraud Signal Report

suspicious_data.to_csv("fraud_signal_report.csv", index=False)

print("\nFraud Signal Report saved successfully!") 
# Business Insights

print("\nBUSINESS INSIGHTS")
print("-----------------")

print("1. Most transactions are normal.")
print("2. Two transactions have unusually high amounts.")
print("3. High-value transactions need further verification.")
print("4. Statistical signals can help identify unusual activity.")
print("5. Unusual amount alone does not confirm fraud.") 