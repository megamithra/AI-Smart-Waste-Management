import matplotlib.pyplot as plt
import pandas as pd
import os


DATASET_PATH = "dataset/waste_data.csv"
CHART_FOLDER = "static/charts"


def load_data():

    return pd.read_csv(DATASET_PATH)


# ---------------- BAR CHART ---------------- #

def generate_bar_chart():

    data = load_data()

    bins = [
        "Low (<40)",
        "Medium (40-69)",
        "High (70+)"
    ]

    low = len(data[data["Fill_Level"] < 40])

    medium = len(
        data[
            (data["Fill_Level"] >= 40) &
            (data["Fill_Level"] < 70)
        ]
    )

    high = len(
        data[data["Fill_Level"] >= 70]
    )

    values = [low, medium, high]

    plt.figure(figsize=(7, 4))

    plt.bar(bins, values)

    plt.title("Waste Fill Level Distribution")
    plt.xlabel("Fill Level")
    plt.ylabel("Number of Bins")

    plt.tight_layout()

    os.makedirs(CHART_FOLDER, exist_ok=True)

    plt.savefig(
        f"{CHART_FOLDER}/fill_level_chart.png"
    )

    plt.close()


# ---------------- PIE CHART ---------------- #

def generate_pie_chart():

    data = load_data()

    waste_counts = data["Waste_Type"].value_counts()

    plt.figure(figsize=(5, 5))

    plt.pie(
        waste_counts.values,
        labels=waste_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Waste Type Distribution")

    plt.tight_layout()

    os.makedirs(CHART_FOLDER, exist_ok=True)

    plt.savefig(
        f"{CHART_FOLDER}/waste_type_chart.png"
    )

    plt.close()


# ---------------- LINE CHART ---------------- #

def generate_line_chart():

    data = load_data()

    # Sort bins according to Bin ID
    data = data.sort_values("Bin_ID")

    plt.figure(figsize=(8, 4))

    plt.plot(
        data["Bin_ID"],
        data["Fill_Level"],
        marker="o"
    )

    plt.title("Bin Fill Level Trend")

    plt.xlabel("Bin ID")

    plt.ylabel("Fill Level (%)")

    plt.xticks(rotation=45)

    plt.grid(True)

    plt.tight_layout()

    os.makedirs(CHART_FOLDER, exist_ok=True)

    plt.savefig(
        f"{CHART_FOLDER}/collection_trend.png"
    )

    plt.close()