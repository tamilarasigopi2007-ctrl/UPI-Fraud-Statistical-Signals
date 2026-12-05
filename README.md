# UPI Fraud Statistical Signals Analysis

## Project Overview
This project analyzes UPI transaction data using statistical methods to identify unusual transaction patterns that may indicate potential fraud.

## Objective
To detect suspicious transaction signals based on transaction amount and statistical analysis.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib

## Dataset
The project uses a sample dataset containing:
- Transaction ID
- Transaction Amount
- Transaction Type

## Analysis Performed
- Data inspection
- Descriptive statistical analysis
- Mean and median calculation
- Interquartile Range (IQR) based outlier detection
- Suspicious transaction identification
- Data quality checking
- Fraud signal report generation
- Business insights

## Results
- Total Transactions: 10
- Suspicious Transactions: 2
- Suspicious Transaction Percentage: 20%
- IQR Upper Limit: 2475

High-value transactions were identified as unusual signals. Unusual transaction amounts alone do not confirm fraud and require further verification.

## How to Run
```bash
python upi_fraud_analysis.py
```

## Disclaimer
This project uses sample data for educational and statistical analysis purposes only.
