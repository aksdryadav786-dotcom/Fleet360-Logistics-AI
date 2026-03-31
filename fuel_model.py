import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# 1. Data load karein
df = pd.read_csv('Fleet360_Mumbai_Logistics_Data.csv')

# 2. Machine ko kya sikhana hai? (Inputs and Output)
# Hum chahte hain ki AI Distance aur Load dekh kar Fuel bataye
X = df[['Distance_KM', 'Load_Weight_Tons']] 
y = df['Fuel_Used_Ltr'] 

# 3. Data ko Train aur Test mein baantein
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Model ko Train karein
model = LinearRegression()
model.fit(X_train, y_train)

# 5. AI se Prediction karwayein
# Maan lijiye: 120 KM jana hai aur 8 Ton load hai
new_distance = 120
new_load = 8
prediction = model.predict([[new_distance, new_load]])

print("\n" + "="*30)
print("   FLEET360 AI PREDICTION")
print("="*30)
print(f"Route Distance: {new_distance} KM")
print(f"Load Weight:    {new_load} Tons")
print(f"Predicted Fuel: {prediction[0]:.2f} Litres")
print("="*30)
