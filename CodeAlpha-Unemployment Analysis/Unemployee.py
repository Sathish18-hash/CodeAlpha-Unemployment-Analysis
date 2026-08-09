import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv(r"C:\Users\Vishwa S\Documents\project\CodeAlpha-Unemployee\Unemployee\Unemployment_Rate_upto_11_2020.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)

# Display first 5 rows
print("First 5 Rows")
print(df.head())

# Check missing values
print("\nMissing Values")
print(df.isnull().sum())

# Remove missing values
df = df.dropna()

# Basic Statistics
print("\nAverage Unemployment Rate:")
print(df["Estimated Unemployment Rate (%)"].mean())

print("\nMaximum Unemployment Rate:")
print(df["Estimated Unemployment Rate (%)"].max())

print("\nMinimum Unemployment Rate:")
print(df["Estimated Unemployment Rate (%)"].min())

# -------------------------------
# Average unemployment by month
# -------------------------------
monthly = df.groupby("Date")["Estimated Unemployment Rate (%)"].mean()

plt.figure(figsize=(10,5))
plt.plot(monthly.index, monthly.values, marker='o')
plt.title("Average Unemployment Rate in India (2020)")
plt.xlabel("Month")
plt.ylabel("Unemployment Rate (%)")
plt.grid(True)
plt.xticks(rotation=45)
plt.show()

# -------------------------------
# Top 10 States
# -------------------------------
state = df.groupby("Region")["Estimated Unemployment Rate (%)"].mean()
state = state.sort_values(ascending=False)

plt.figure(figsize=(10,5))
state.head(10).plot(kind="bar")
plt.title("Top 10 States by Average Unemployment Rate")
plt.xlabel("State")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=45)
plt.show()

# -------------------------------
# COVID-19 Impact
# -------------------------------
before = df[df["Date"] < "2020-04-01"]["Estimated Unemployment Rate (%)"].mean()
after = df[df["Date"] >= "2020-04-01"]["Estimated Unemployment Rate (%)"].mean()

print("\nAverage Before COVID Lockdown :", round(before,2), "%")
print("Average During COVID :", round(after,2), "%")

# -------------------------------
# Seasonal Trend
# -------------------------------
df["Month"] = df["Date"].dt.month_name()

season = df.groupby("Month")["Estimated Unemployment Rate (%)"].mean()

print("\nMonthly Average Unemployment")
print(season)