import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# 1. Load the dummy data
# Ensure you have created cars.csv in the same folder!
df = pd.read_csv('cars.csv')

# 2. Select Features (Inputs) and Target (Output)
# We want to predict Price (y) based on Year and Mileage (X)
X = df[['year', 'mileage']]
y = df['price']

# 3. Train the Model
model = LinearRegression()
model.fit(X, y)

# 4. Save the Model
# We "pickle" it (save it to a file) so the website can use it later
with open('car_price_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("✅ Success! Model trained and saved as 'car_price_model.pkl'")