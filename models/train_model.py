import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
import joblib

# Load dataset
data = pd.read_csv("../dataset/waste_data.csv")

# Convert text to numbers
le_location = LabelEncoder()
le_waste = LabelEncoder()
le_traffic = LabelEncoder()
le_output = LabelEncoder()

data["Location"] = le_location.fit_transform(data["Location"])
data["Waste_Type"] = le_waste.fit_transform(data["Waste_Type"])
data["Traffic"] = le_traffic.fit_transform(data["Traffic"])
data["Collection_Required"] = le_output.fit_transform(data["Collection_Required"])

# Features and Target
X = data[["Location", "Fill_Level", "Waste_Type", "Traffic"]]
y = data["Collection_Required"]

# Train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

# Save model
joblib.dump(model, "waste_model.pkl")

print("✅ Model trained successfully!")