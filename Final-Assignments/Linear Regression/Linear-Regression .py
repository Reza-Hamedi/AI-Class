from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import pandas as pd

# ------------------------------
# Preprocess, Read Dataset, train_test_split
df = pd.read_csv('car_price.csv')
scaler = StandardScaler()
X = df.drop('price_usd', axis=1)
y = df["price_usd"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# ------------------------------
# Model
model = LinearRegression().fit(X_train, y_train)
y_pred = model.predict(X_test)

# ------------------------------
# Evaluate the model
MSE = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {MSE}")
print(f"RMSE: {MSE ** 0.5:.2f}")
print(f"R2 Score: {r2_score(y_test, y_pred):.2%}")

# ------------------------------
# New cars
new_cars = [
    {"car_age_years": 0.5, "mileage_km": 6800},
    {"car_age_years": 2.5, "mileage_km": 34500},
    {"car_age_years": 4.2, "mileage_km": 61200},
    {"car_age_years": 6.0, "mileage_km": 89000},
    {"car_age_years": 8.5, "mileage_km": 124500},
    {"car_age_years": 11.0, "mileage_km": 168000},
    {"car_age_years": 14.5, "mileage_km": 215000},
    {"car_age_years": 17.0, "mileage_km": 278000},
]
new_cars_df = pd.DataFrame(new_cars)
new_cars_df_scaled = scaler.transform(new_cars_df)
new_cars_df["predict"] = model.predict(new_cars_df_scaled)
print(new_cars_df)