import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

# Page Setup
st.set_page_config(page_title="Fleet360 Logistics Dashboard", layout="wide")
st.title("🚚 Project Fleet360: Logistics AI Dashboard")
st.markdown("### Mumbai Transport Operations - Fuel Cost Predictor")

# 1. Data Load & Model Training
# Pakka karlein ki aapki CSV file isi folder mein hai
df = pd.read_csv('Fleet360_Mumbai_Logistics_Data.csv')
X = df[['Distance_KM', 'Load_Weight_Tons']]
y = df['Fuel_Used_Ltr']
model = LinearRegression().fit(X, y)

# 2. Sidebar for Inputs
st.sidebar.header("Trip Details Daalein")
dist = st.sidebar.slider("Distance (KM)", 10, 500, 100)
weight = st.sidebar.slider("Load Weight (Tons)", 1, 25, 5)

# 3. AI Prediction Logic
prediction = model.predict(pd.DataFrame([[dist, weight]], columns=['Distance_KM', 'Load_Weight_Tons']))


# 4. Main Dashboard Layout
col1, col2 = st.columns(2)

with col1:
    st.info("### AI Prediction")
    st.metric(label="Estimated Fuel Needed", value=f"{prediction[0]:.2f} Litres")
    st.write(f"Agar aap **{dist} KM** jaate hain aur **{weight} Ton** load le jate hain, toh itna fuel lagega.")

with col2:
    st.success("### Cost Estimation")
    cost = prediction[0] * 94.27 # Mumbai Diesel Price
    st.metric(label="Estimated Fuel Cost (₹)", value=f"₹{cost:,.2f}")

# 5. Data Chart
st.divider()
st.subheader("Historical Data: Distance vs Fuel")
st.scatter_chart(data=df, x='Distance_KM', y='Fuel_Used_Ltr', color='Vehicle_Type')
