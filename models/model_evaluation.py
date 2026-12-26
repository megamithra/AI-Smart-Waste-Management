import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import LeaveOneOut, cross_val_predict
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

# ---------------------------------------
# 1. Load Dataset
# ---------------------------------------

data = pd.read_csv("dataset/waste_data.csv")

print("\n" + "=" * 50)
print("       ML MODEL EVALUATION")
print("=" * 50)

print(f"\nDataset Size: {len(data)} rows")

# ---------------------------------------
# 2. Encode Categorical Features
# ---------------------------------------

le_location = LabelEncoder()
le_waste = LabelEncoder()
le_traffic = LabelEncoder()
le_output = LabelEncoder()

data["Location"] = le_location.fit_transform(data["Location"])
data["Waste_Type"] = le_waste.fit_transform(data["Waste_Type"])
data["Traffic"] = le_traffic.fit_transform(data["Traffic"])
data["Collection_Required"] = le_output.fit_transform(
    data["Collection_Required"]
)

# ---------------------------------------
# 3. Features and Target
# ---------------------------------------

X = data[
    ["Location", "Fill_Level", "Waste_Type", "Traffic"]
]

y = data["Collection_Required"]

# ---------------------------------------
# 4. Decision Tree Model
# ---------------------------------------

model = DecisionTreeClassifier(random_state=42)

# ---------------------------------------
# 5. Leave-One-Out Cross Validation
# ---------------------------------------

loo = LeaveOneOut()

predictions = cross_val_predict(
    model,
    X,
    y,
    cv=loo
)

# ---------------------------------------
# 6. Evaluation Metrics
# ---------------------------------------

accuracy = accuracy_score(y, predictions)

precision = precision_score(
    y,
    predictions,
    zero_division=0
)

recall = recall_score(
    y,
    predictions,
    zero_division=0
)

f1 = f1_score(
    y,
    predictions,
    zero_division=0
)

cm = confusion_matrix(y, predictions)

# ---------------------------------------
# 7. Display Results
# ---------------------------------------

print("\nModel: Decision Tree Classifier")

print("\nEvaluation Results")
print("-" * 30)

print(f"Accuracy  : {accuracy * 100:.2f}%")
print(f"Precision : {precision * 100:.2f}%")
print(f"Recall    : {recall * 100:.2f}%")
print(f"F1 Score  : {f1 * 100:.2f}%")

print("\nConfusion Matrix")
print(cm)

print("\n" + "=" * 50)
print("       EVALUATION COMPLETED")
print("=" * 50)