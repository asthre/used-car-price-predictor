import streamlit as st
import pandas as pd
import pickle

# 1. Load the trained model
with open('car_price_model.pkl', 'rb') as f:
    model = pickle.load(f)

# 2. Page Config
st.set_page_config(page_title="Fair Price Engine PH", page_icon="🇵🇭", layout="centered")

# 3. Header
st.title("🇵🇭 Used Car Price Predictor")
st.markdown("### Presyong Tapat, Walang Gulat.")
st.markdown("---")

# 4. Sidebar Inputs
with st.sidebar:
    st.header("⚙️ Car Details")
    
    # Updated list for PH context
    car_model = st.selectbox("Select Model", ["Toyota Vios", "Toyota Wigo", "Toyota Innova", "Mitsubishi Mirage"])
    
    year = st.slider("Manufacturing Year", 2010, 2025, 2019)
    mileage = st.number_input("Mileage (km)", 0, 300000, 50000, step=5000)
    
    calculate_btn = st.button("💰 Calculate Price", type="primary")

# 5. Main Logic
if calculate_btn:
    input_data = pd.DataFrame([[year, mileage]], columns=['year', 'mileage'])
    prediction = model.predict(input_data)
    fair_price = prediction[0]
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Fair Market Value")
        # Updated to Peso sign
        st.markdown(f"<h1 style='color: #007bff;'>₱{fair_price:,.2f}</h1>", unsafe_allow_html=True)
        st.caption(f"Estimated for a {year} model with {mileage:,} km")

    with col2:
        st.info("💡 **Negotiation Tip:**")
        st.write(f"Good deal if below **₱{fair_price * 0.95:,.0f}**.")
        st.write(f"Walk away if above **₱{fair_price * 1.10:,.0f}**.")

    # 6. Graph
    st.markdown("---")
    st.subheader("📉 Value Drop Over Time")
    
    # Generate chart data
    years_range = range(2015, 2026)
    prices = [model.predict(pd.DataFrame([[y, mileage]], columns=['year', 'mileage']))[0] for y in years_range]
    
    chart_data = pd.DataFrame({'Year': years_range, 'Price (PHP)': prices})
    st.line_chart(chart_data, x='Year', y='Price (PHP)')

else:
    st.info("👈 Enter details in the sidebar to get a price estimate!")