import pandas as pd

# Create sample retail sales data
data = {
    "Date": pd.date_range(start="2024-01-01", periods=15),
    "Sales": [
        12000, 15000, 11000, 18000, 16000,
        14000, 20000, 19000, 17000, 21000,
        22000, 18000, 16000, 23000, 25000
    ]
}

df = pd.DataFrame(data)

# Save to CSV
df.to_csv("retail_sales.csv", index=False)

print("✅ retail_sales.csv file created successfully")
