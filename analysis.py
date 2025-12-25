import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("retail_sales.csv")

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])
df = df.sort_values("Date")

# Basic analysis
print("📊 Basic Statistics")
print(df['Sales'].describe())

# Daily sales fluctuation
df['Daily Change'] = df['Sales'].diff()

# Plot daily revenue trend
sns.set(style="whitegrid")

plt.figure(figsize=(10,5))
plt.plot(df['Date'], df['Sales'], marker='o')
plt.title("Daily Revenue Trend")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.show()

# Plot daily fluctuation
plt.figure(figsize=(10,5))
plt.bar(df['Date'], df['Daily Change'])
plt.title("Daily Sales Fluctuation")
plt.xlabel("Date")
plt.ylabel("Change in Sales")
plt.show()
