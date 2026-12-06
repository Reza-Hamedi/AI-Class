import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import matplotlib.pyplot as plt

calories = pd.read_csv('calories.csv')
exercise = pd.read_csv('exercise.csv')

df = pd.merge(calories, exercise, on='User_ID')
print(df.head()); df.info(); print(df.describe()); print(df.isnull().sum())

df['Gender'] = df['Gender'].map({'male':0, 'female':1} )
X = df.drop(['User_ID', 'Calories'], axis=1)
y = df['Calories']

print(X.head()); print(X.shape); print(y.shape)

X_train, X_test, Y_train, Y_test = train_test_split(X, y, test_size = 0.2, random_state= 42)
print(X_train.shape); print(X_test.shape)

model = LinearRegression()
model.fit(X_train, Y_train)
y_pred = model.predict(X_test)

MSE = mean_squared_error(Y_test, y_pred)
print(f"Mean Squared Error: {MSE}")

for i in range(0,4):
    print(f"Predicted Calories: {y_pred[i]:.2f}, Actual Calories: {Y_test.values[i]}")

# y = (w_1 * x_1) + (w_2 * x_2) + (w_3 * x_3) + ... + (w_n * x_n) + b
coefficients = list(zip(X.columns, model.coef_))
for feature, coef in coefficients:
    print(f"Feature: {feature}, Coefficient: {coef:.4f}")

# Plotting the predicted vs actual values
plt.figure(figsize=(8, 6))
plt.scatter(Y_test, y_pred, alpha=0.3, s=15, color='royalblue', label='Predictions')

min_val = Y_test.min()
max_val = Y_test.max()
plt.plot([min_val, max_val], [min_val, max_val], color='red', linestyle='--', linewidth=2, label='Ideal Fit (y = x)')

plt.xlabel('Actual Calories')
plt.ylabel('Predicted Calories')
plt.title('Linear Regression: Actual vs Predicted Calories')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()