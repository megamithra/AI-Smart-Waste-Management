from flask import Flask, render_template, request
import pandas as pd
import joblib

from models.fuzzy_logic import get_priority
from models.genetic_algorithm import get_best_route
from models.evaluation_engine import evaluate_model

from models.chart_generator import (
    generate_bar_chart,
    generate_pie_chart,
    generate_line_chart
)


# =========================================================
# FLASK APPLICATION
# =========================================================

app = Flask(__name__)


# =========================================================
# FILE PATHS
# =========================================================

DATASET_PATH = "dataset/waste_data.csv"
MODEL_PATH = "models/waste_model.pkl"


# =========================================================
# LOAD MACHINE LEARNING MODEL
# =========================================================

model = joblib.load(MODEL_PATH)


# =========================================================
# HOME PAGE
# =========================================================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# =========================================================
# DASHBOARD
# =========================================================

@app.route("/dashboard")
def dashboard():

    data = pd.read_csv(DATASET_PATH)

    # ---------------------------------------------
    # TOTAL BINS
    # ---------------------------------------------

    total_bins = len(data)

    # ---------------------------------------------
    # COLLECTION STATISTICS
    # ---------------------------------------------

    collection_required = len(
        data[data["Collection_Required"] == "Yes"]
    )

    collection_not_required = len(
        data[data["Collection_Required"] == "No"]
    )

    # ---------------------------------------------
    # PRIORITY COUNTERS
    # ---------------------------------------------

    high_priority = 0
    medium_priority = 0
    low_priority = 0

    # ---------------------------------------------
    # BIN INFORMATION
    # ---------------------------------------------

    bins = []

    for _, row in data.iterrows():

        fill = int(row["Fill_Level"])
        traffic = str(row["Traffic"])

        # Fuzzy Logic
        priority = get_priority(
            fill,
            traffic
        )

        # Priority count
        if "High" in priority:

            high_priority += 1

        elif "Medium" in priority:

            medium_priority += 1

        else:

            low_priority += 1

        # Collection status
        if str(
            row["Collection_Required"]
        ).lower() == "yes":

            status = "Collection Required"

        else:

            status = "Not Required"

        # Store bin information
        bins.append({

            "bin_id": str(row["Bin_ID"]),

            "location": str(row["Location"]),

            "fill": fill,

            "waste": str(row["Waste_Type"]),

            "traffic": traffic,

            "priority": priority,

            "status": status

        })

    # =================================================
    # GENETIC ALGORITHM
    # =================================================

    try:

        best_route, total_distance = get_best_route()

    except Exception as e:

        print(
            "Genetic Algorithm Error:",
            e
        )

        best_route = []
        total_distance = 0

    # =================================================
    # CHART GENERATION
    # =================================================

    try:

        generate_bar_chart()
        generate_pie_chart()
        generate_line_chart()

    except Exception as e:

        print(
            "Chart generation warning:",
            e
        )

    # =================================================
    # DEBUG OUTPUT
    # =================================================

    print("----------------------------------------")
    print("DASHBOARD DATA")
    print("Total Bins:", total_bins)
    print("Collection Required:", collection_required)
    print("Collection Not Required:", collection_not_required)
    print("High Priority:", high_priority)
    print("Medium Priority:", medium_priority)
    print("Low Priority:", low_priority)
    print("Optimized Distance:", total_distance)
    print("----------------------------------------")

    # =================================================
    # SEND DATA TO DASHBOARD
    # =================================================

    return render_template(

        "dashboard.html",

        total_bins=total_bins,

        collection_required=collection_required,

        collection_not_required=collection_not_required,

        high_priority=high_priority,

        medium_priority=medium_priority,

        low_priority=low_priority,

        total_distance=total_distance,

        bins=bins,

        best_route=best_route

    )


# =========================================================
# PREDICTION PAGE
# =========================================================

@app.route("/prediction")
def prediction():

    return render_template(
        "prediction.html"
    )


# =========================================================
# MACHINE LEARNING PREDICTION
# =========================================================

@app.route(
    "/predict",
    methods=["POST"]
)
def predict():

    try:

        # ---------------------------------------------
        # GET INPUT VALUES
        # ---------------------------------------------

        location = int(
            request.form["location"]
        )

        fill = int(
            request.form["fill"]
        )

        waste = int(
            request.form["waste"]
        )

        traffic = int(
            request.form["traffic"]
        )

        # ---------------------------------------------
        # ML PREDICTION
        # ---------------------------------------------

        prediction_result = model.predict([

            [
                location,
                fill,
                waste,
                traffic
            ]

        ])

        # ---------------------------------------------
        # COLLECTION DECISION
        # ---------------------------------------------

        if prediction_result[0] == 1:

            result = "✅ Collection Required"

        else:

            result = "❌ Collection Not Required"

        # ---------------------------------------------
        # TRAFFIC NAME
        # ---------------------------------------------

        traffic_names = [
            "Low",
            "Medium",
            "High"
        ]

        if traffic < 0 or traffic > 2:

            traffic = 0

        traffic_name = traffic_names[traffic]

        # ---------------------------------------------
        # FUZZY PRIORITY
        # ---------------------------------------------

        priority = get_priority(
            fill,
            traffic_name
        )

        # ---------------------------------------------
        # RETURN RESULT
        # ---------------------------------------------

        return render_template(

            "prediction.html",

            result=result,

            priority=priority

        )

    except Exception as e:

        print(
            "Prediction Error:",
            e
        )

        return render_template(

            "prediction.html",

            result="⚠ Prediction Error",

            priority=str(e)

        )


# =========================================================
# ROUTE OPTIMIZATION
# =========================================================

@app.route("/route")
def route():

    try:

        best_route, total_distance = get_best_route()

        return render_template(

            "route.html",

            route=best_route,

            distance=total_distance

        )

    except Exception as e:

        print(
            "Route Error:",
            e
        )

        return render_template(

            "route.html",

            route=[],

            distance=0,

            error=str(e)

        )


# =========================================================
# REPORTS
# =========================================================

@app.route("/reports")
def reports():

    # ---------------------------------------------
    # LOAD DATASET
    # ---------------------------------------------

    data = pd.read_csv(
        DATASET_PATH
    )

    # ---------------------------------------------
    # TOTAL BINS
    # ---------------------------------------------

    total_bins = len(data)

    # ---------------------------------------------
    # COLLECTION STATISTICS
    # ---------------------------------------------

    collection_required = len(
        data[
            data["Collection_Required"] == "Yes"
        ]
    )

    collection_not_required = len(
        data[
            data["Collection_Required"] == "No"
        ]
    )

    # ---------------------------------------------
    # PRIORITY COUNTERS
    # ---------------------------------------------

    high_priority = 0
    medium_priority = 0
    low_priority = 0

    # ---------------------------------------------
    # FUZZY PRIORITY CALCULATION
    # ---------------------------------------------

    for _, row in data.iterrows():

        fill = int(
            row["Fill_Level"]
        )

        traffic = str(
            row["Traffic"]
        )

        priority = get_priority(
            fill,
            traffic
        )

        if "High" in priority:

            high_priority += 1

        elif "Medium" in priority:

            medium_priority += 1

        else:

            low_priority += 1

    # ---------------------------------------------
    # WASTE TYPE STATISTICS
    # ---------------------------------------------

    waste_counts = (
        data["Waste_Type"]
        .value_counts()
        .to_dict()
    )

    # ---------------------------------------------
    # TRAFFIC STATISTICS
    # ---------------------------------------------

    traffic_counts = (
        data["Traffic"]
        .value_counts()
        .to_dict()
    )

    # ---------------------------------------------
    # GENETIC ALGORITHM
    # ---------------------------------------------

    try:

        best_route, total_distance = get_best_route()

    except Exception as e:

        print(
            "Genetic Algorithm Error:",
            e
        )

        best_route = []
        total_distance = 0

    # ---------------------------------------------
    # DEBUG OUTPUT
    # ---------------------------------------------

    print("----------------------------------------")
    print("REPORT DATA")
    print("Total Bins:", total_bins)
    print("Collection Required:", collection_required)
    print("Collection Not Required:", collection_not_required)
    print("High Priority:", high_priority)
    print("Medium Priority:", medium_priority)
    print("Low Priority:", low_priority)
    print("Optimized Distance:", total_distance)
    print("----------------------------------------")

    # ---------------------------------------------
    # SEND DATA TO REPORT PAGE
    # ---------------------------------------------

    return render_template(

        "reports.html",

        total_bins=total_bins,

        collection_required=collection_required,

        collection_not_required=collection_not_required,

        high_priority=high_priority,

        medium_priority=medium_priority,

        low_priority=low_priority,

        total_distance=total_distance,

        waste_counts=waste_counts,

        traffic_counts=traffic_counts,

        best_route=best_route

    )


# =========================================================
# ML MODEL EVALUATION
# =========================================================

@app.route("/evaluation")
def evaluation():

    try:

        results = evaluate_model()

        return render_template(

            "evaluation.html",

            accuracy=results["accuracy"],

            precision=results["precision"],

            recall=results["recall"],

            f1=results["f1"],

            cm=results["cm"]

        )

    except Exception as e:

        print(
            "Evaluation Error:",
            e
        )

        return render_template(

            "evaluation.html",

            accuracy="N/A",

            precision="N/A",

            recall="N/A",

            f1="N/A",

            cm=[
                [0, 0],
                [0, 0]
            ]

        )


# =========================================================
# FUZZY LOGIC PRIORITY
# =========================================================

@app.route(
    "/fuzzy-priority",
    methods=["GET", "POST"]
)
def fuzzy_priority():

    priority = None
    fill = None
    traffic = None

    if request.method == "POST":

        try:

            # -----------------------------------------
            # GET INPUT
            # -----------------------------------------

            fill = int(
                request.form["fill"]
            )

            traffic = request.form[
                "traffic"
            ]

            # -----------------------------------------
            # VALIDATION
            # -----------------------------------------

            if fill < 0 or fill > 100:

                priority = "Invalid Fill Level"

            elif traffic not in [
                "Low",
                "Medium",
                "High"
            ]:

                priority = "Invalid Traffic"

            else:

                # -------------------------------------
                # FUZZY LOGIC
                # -------------------------------------

                priority = get_priority(
                    fill,
                    traffic
                )

        except Exception as e:

            print(
                "Fuzzy Logic Error:",
                e
            )

            priority = "⚠ Fuzzy Logic Error"

    return render_template(

        "fuzzy_priority.html",

        priority=priority,

        fill=fill,

        traffic=traffic

    )


# =========================================================
# START APPLICATION
# =========================================================

if __name__ == "__main__":

    app.run(

        debug=True,

        host="127.0.0.1",

        port=5000

    )