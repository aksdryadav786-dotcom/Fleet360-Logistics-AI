import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Data load karein
df = pd.read_csv('Fleet360_Mumbai_Logistics_Data.csv')

# 1. Route ke hisaab se total fuel cost kitni hai?
plt.figure(figsize=(10, 6))
route_cost = df.groupby('Route')['Total_Fuel_Cost'].sum().sort_values(ascending=False)
route_cost.plot(kind='bar', color='skyblue')

plt.title('Mumbai Routes: Total Fuel Cost (1 Year)')
plt.ylabel('Total Cost (₹)')
plt.xlabel('Route Name')
plt.xticks(rotation=45)
plt.tight_layout()

# Graph dikhayein
plt.show()

# 2. Load Weight vs Fuel Used (Dekhne ke liye ki relation kaisa hai)
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='Load_Weight_Tons', y='Fuel_Used_Ltr', hue='Vehicle_Type')
plt.title('Weight vs Fuel Consumption')
plt.show()
