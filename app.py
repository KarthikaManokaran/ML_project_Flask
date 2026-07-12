from flask import Flask, render_template, request
import pandas as pd
from datetime import datetime
import os

from src.combination_generator import generate_predictions

app = Flask(__name__)


# =====================================================
# Helper Functions
# =====================================================

def load_prediction_table():
    file_path = "data/processed/top10_predictions.csv"

    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        return df
    else:
        return pd.DataFrame()


def load_score_table():
    file_path = "data/processed/ensemble_scores.csv"

    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        return df
    else:
        return pd.DataFrame()


def load_backtest_table():
    file_path = "data/processed/backtesting_results.csv"

    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        return df
    else:
        return pd.DataFrame()


# =====================================================
# Home Page
# =====================================================

@app.route("/", methods=["GET", "POST"])
def home():

    success_message = None
    last_generated = None

    # -----------------------------------------
    # Generate Prediction
    # -----------------------------------------

    if request.method == "POST":

        try:

            generate_predictions()

            success_message = "✅ New Predictions Generated Successfully"

            last_generated = datetime.now().strftime(
                "%d-%m-%Y %I:%M:%S %p"
            )

        except Exception as e:

            success_message = f"❌ Error : {e}"

    # -----------------------------------------
    # Load Data
    # -----------------------------------------

    prediction_df = load_prediction_table()

    score_df = load_score_table()

    backtest_df = load_backtest_table()

    # -----------------------------------------
    # Statistics
    # -----------------------------------------

    total_predictions = len(prediction_df)

    total_ranked_numbers = len(score_df)

    total_draws = 0

    best_score = 0

    top_number = "-"

    if not score_df.empty:

        total_draws = total_ranked_numbers

        top_number = int(score_df.iloc[0]["Number"])

    if not prediction_df.empty:

        best_score = round(
            prediction_df["Score"].max(),
            2
        )

    # -----------------------------------------
    # Convert Tables
    # -----------------------------------------

    prediction_table = prediction_df.to_html(

        classes="table table-striped table-hover",

        index=False,

        border=0

    )

    score_table = score_df.head(20).to_html(

        classes="table table-striped table-hover",

        index=False,

        border=0

    )

    backtest_table = backtest_df.to_html(

        classes="table table-striped table-hover",

        index=False,

        border=0

    )

    # -----------------------------------------
    # Render
    # -----------------------------------------

    return render_template(

        "index.html",

        prediction_table=prediction_table,

        score_table=score_table,

        backtest_table=backtest_table,

        success_message=success_message,

        last_generated=last_generated,

        total_predictions=total_predictions,

        total_ranked_numbers=total_ranked_numbers,

        total_draws=total_draws,

        best_score=best_score,

        top_number=top_number

    )


# =====================================================
# Run
# =====================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )
    