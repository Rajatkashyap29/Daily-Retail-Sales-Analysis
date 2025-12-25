import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("retail_sales.csv")
df['Date'] = pd.to_datetime(df['Date'])

sns.set(style="whitegrid")

plt.figure(figsize=(12,6))

# Revenue trend
plt.subplot(1,2,1)
plt.plot(df['Date'], df['Sales'])
plt.title("Revenue Trend")
plt.xlabel("Date")
plt.ylabel("Sales")

# Sales distribution
plt.subplot(1,2,2)
sns.histplot(df['Sales'], kde=True)
plt.title("Sales Distribution")

plt.tight_layout()
plt.show()
