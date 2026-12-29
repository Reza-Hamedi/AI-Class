from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt
import pandas as pd

# Read Dataset
df = pd.read_csv('hiring_eligibility.csv')

# Train Test Split
X = df.drop('decision', axis=1)
y = df["decision"]
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42, test_size=0.2 )

# Model
model = DecisionTreeClassifier(criterion='entropy', max_depth=5, random_state=42, max_leaf_nodes=10)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Test Accuracy: {accuracy:.2%}")

# Predict New Candidates
new_applicants = [
    {"years_of_experience": 0.5, "technical_score": 45.0, "interview_score": 50.0},
    {"years_of_experience": 2.0, "technical_score": 68.5, "interview_score": 62.0},
    {"years_of_experience": 6.5, "technical_score": 84.0, "interview_score": 79.5},
    {"years_of_experience": 11.0, "technical_score": 52.0, "interview_score": 41.0},
    {"years_of_experience": 4.0, "technical_score": 76.0, "interview_score": 73.5},
    {"years_of_experience": 1.2, "technical_score": 88.0, "interview_score": 82.0},
    {"years_of_experience": 8.5, "technical_score": 38.5, "interview_score": 74.0},
    {"years_of_experience": 5.0, "technical_score": 64.0, "interview_score": 66.5},
]
new_applicants_df = pd.DataFrame(new_applicants)
new_applicants_df["prediction"] = model.predict(new_applicants_df)
print("*"*30)
print(new_applicants_df)

# Plot Tree
class_names = [str(c) for c in model.classes_]
feature_names = list(X.columns)
plt.figure(figsize=(16,8))
plot_tree(model, feature_names= feature_names, class_names=class_names, filled=True, rounded=True)
plt.title("Decision Tree - Hiring Eligibility", fontsize=16, loc='center', fontweight='bold')
plt.savefig("Decision_Tree.png")
plt.show()