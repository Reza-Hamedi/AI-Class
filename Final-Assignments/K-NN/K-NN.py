import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

# -------------------------------------------
# Read Dataset
df = pd.read_csv('activity_recognition.csv')

# -------------------------------------------
# Inspecting Data
HEAD = list((x for x in df.head()))
CLASS = df['activity'].unique()
HAS_MISSING_VALUES = df.isnull()

print("-"*30 + "Dataset Head:" + "\n")
for i, v in enumerate(HEAD):
    print(f"index: {i} , value: {v}")
print("-"*30 + "Classes:","\n")
for i, v in enumerate(CLASS):
    print(f"index: {i} , value: {v}")





# -------------------------------------------
# {Split train(80%) and test(20%)} AND  {Scaling Data | z = (x - u) / s}
# Where z is the new value, x is the original value, u is the mean and s is the standard deviation.

scaler = StandardScaler()
X = df.drop(['activity'], axis=1)
y = df['activity']
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42, test_size=0.2, shuffle=True)
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
# -------------------------------------------
# Model
model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("-"*30)
print(f"Accuracy: {accuracy:.2f}")

# -------------------------------------------
# Prediction New Data
new_people_data = [
    {"steps_per_min": 1,"speed_kmph":0.08, "heart_rate_bpm": 72.5 },
    {"steps_per_min": 102,"speed_kmph":4.95, "heart_rate_bpm": 108.0 },
    {"steps_per_min": 172,"speed_kmph":11.8, "heart_rate_bpm": 162.4 },
    {"steps_per_min": 0,"speed_kmph":0.02, "heart_rate_bpm": 66.0 },
    {"steps_per_min": 118,"speed_kmph":5.7, "heart_rate_bpm": 119.5 },
    {"steps_per_min": 155,"speed_kmph":9.6, "heart_rate_bpm": 148.2 },
    {"steps_per_min": 4,"speed_kmph":0.35, "heart_rate_bpm": 84.0 },
    {"steps_per_min": 136,"speed_kmph":7.3, "heart_rate_bpm": 134.5 },
    {"steps_per_min": 92,"speed_kmph":4.2, "heart_rate_bpm": 99.8 },
    {"steps_per_min": 186,"speed_kmph":13.9, "heart_rate_bpm": 176.0 },
]
new_df = pd.DataFrame(new_people_data)
new_df_scaled = scaler.transform(new_df)
new_df["activity"] = model.predict(new_df)
print("-"*30)
print(new_df)