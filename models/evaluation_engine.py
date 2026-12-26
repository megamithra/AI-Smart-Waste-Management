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


def evaluate_model():

    # Load dataset
    data = pd.read_csv("dataset/waste_data.csv")

    # Encode categorical columns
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

    # Features
    X = data[
        ["Location", "Fill_Level", "Waste_Type", "Traffic"]
    ]

    # Target
    y = data["Collection_Required"]

    # Decision Tree
    model = DecisionTreeClassifier(
        random_state=42
    )

    # Leave-One-Out validation
    loo = LeaveOneOut()

    predictions = cross_val_predict(
        model,
        X,
        y,
        cv=loo
    )

    # Metrics
    accuracy = accuracy_score(
        y,
        predictions
    )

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

    cm = confusion_matrix(
        y,
        predictions
    )

    return {
        "accuracy": round(accuracy * 100, 2),
        "precision": round(precision * 100, 2),
        "recall": round(recall * 100, 2),
        "f1": round(f1 * 100, 2),
        "cm": cm.tolist()
    }