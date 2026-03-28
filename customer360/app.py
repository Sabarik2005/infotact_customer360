from flask import Flask, render_template
import pandas as pd
from database import create_database, get_connection
from analytics import (
    rfm_analysis,
    customer_segments,
    calculate_clv,
    cohort_analysis,
    market_basket_analysis
)

app = Flask(__name__)

create_database()

@app.route("/")
def dashboard():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM customers", conn)

    rfm = rfm_analysis(df)
    rfm = customer_segments(rfm)
    rfm = calculate_clv(rfm)

    cohort = cohort_analysis(df)
    basket_rules = market_basket_analysis(df)

    total_sales = df["amount"].sum()
    whales = (rfm["Segment"] == "Whale Customer").sum()
    churn = (rfm["Segment"] == "Churn Risk").sum()

    top_rule = "No Rules Found"

    if not basket_rules.empty:
        first_rule = basket_rules.iloc[0]
        top_rule = f"{list(first_rule['antecedents'])} → {list(first_rule['consequents'])}"

    return render_template(
        "index.html",
        sales=total_sales,
        whales=whales,
        churn=churn,
        basket_rule=top_rule,
        region_sales=df.groupby("region")["amount"].sum().to_dict(),
        product_sales=df.groupby("product")["quantity"].sum().to_dict()
    )

if __name__ == "__main__":
    app.run(debug=True)