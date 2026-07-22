import numpy as np
import pandas as pd
df = pd.read_csv(r"C:\Users\Personal\Desktop\responses.csv")
print("Dataset Shape")
print(df.shape)
print("\nRows:", df.shape[0])
print("Columns:", df.shape[1])
print("Data Types")
print(df.dtypes)
print("Missing Values")
print(df.isnull().sum())
print("Duplicate Rows")
print(df.duplicated().sum())
print("\nSummary of Statistics")
print(df.describe().round(2))
print("\nAverage Monthly Allowance")
print(round(np.mean(df["How much is your monthly allowance?"]),2))
print("\nAverage Monthly Earning")
print(round(np.mean(df["How much money do you earn yourself? If none, write 0."]),2))
print("\nAverage Travel Spending")
print(round(np.mean(df["How much money do you spend on commute/travel every month?"]),2))
print("\nAverage Food Spending")
print(round(np.mean(df["How much do you spend on food every month?"]),2))
print("\nAverage Shopping Spending")
print(round(np.mean(df["How much money do you spend shopping every month?"]),2))
print("\nAverage Entertainment Spending")
print(round(np.mean(df["How much money do you spend on amusement every month? (Sports, games, amusement parks)"]),2))
print("\nAverage Spending on Mobile Packages")
print(round(np.mean(df["How much do you spend mobile packages?"]),2))
print("\nAverage Miscellaneous Spending")
print(round(np.mean(df["On average, what are some other miscellaneous costs and how are they?"]),2))
print("\nAverage Savings")
print(round(np.mean(df["average savings per month\n"]),2))
df["Total Spending"] = (
    df["How much do you spend on food every month?"]
    + df["How much money do you spend on commute/travel every month?"]
    + df["How much money do you spend shopping every month?"]
    + df["How much money do you spend on amusement every month? (Sports, games, amusement parks)"]
    + df["On average, what are some other miscellaneous costs and how are they?"]
    + df["How much do you spend mobile packages?"]
)
print("\nAverage Total Spending")
print(df["Total Spending"].mean())
expense_columns = [
"How much do you spend on food every month?",
"How much money do you spend on commute/travel every month?",
"How much money do you spend shopping every month?",
"How much money do you spend on amusement every month? (Sports, games, amusement parks)",
"How much do you spend mobile packages?"
]
print("\nAverage Spending Per Category")
avg_spending = df[expense_columns].mean()
avg_spending.index = [
    "Food",
    "Travel",
    "Shopping",
    "Amusement",
    "Mobile Packages"
]
print(avg_spending)
print("\nHighest Spending Category")
print(avg_spending.idxmax())
print("\nLowest Spending Category")
print(avg_spending.idxmin())
print("\nSavings Statistics")
print(df["average savings per month\n"].describe())
print("\nCorrelation Matrix")
print(df.corr(numeric_only=True))
df.to_csv("SmartPocket_Cleaned.csv", index=False)

