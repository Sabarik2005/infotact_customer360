import pandas as pd
from datetime import datetime
from mlxtend.frequent_patterns import apriori, association_rules


def rfm_analysis(df):
    df["purchase_date"] = pd.to_datetime(df["purchase_date"])

    current_date = datetime.now()

    rfm = df.groupby("customer_id").agg({
        "purchase_date": lambda x: (current_date - x.max()).days,
        "customer_id": "count",
        "amount": "sum"
    })

    rfm.columns = ["Recency", "Frequency", "Monetary"]

    rfm["R_score"] = pd.qcut(rfm["Recency"], 5, labels=[5,4,3,2,1])
    rfm["F_score"] = pd.qcut(rfm["Frequency"].rank(method="first"), 5, labels=[1,2,3,4,5])
    rfm["M_score"] = pd.qcut(rfm["Monetary"], 5, labels=[1,2,3,4,5])

    rfm["RFM_Score"] = (
        rfm["R_score"].astype(str) +
        rfm["F_score"].astype(str) +
        rfm["M_score"].astype(str)
    )

    return rfm


def customer_segments(rfm):
    def segment(score):
        if score.startswith("55"):
            return "Whale Customer"
        elif score.startswith("11"):
            return "Churn Risk"
        else:
            return "Regular"

    rfm["Segment"] = rfm["RFM_Score"].apply(segment)
    return rfm


def calculate_clv(rfm):
    rfm["CLV"] = rfm["Monetary"] * rfm["Frequency"] * 0.3
    return rfm

def cohort_analysis(df):
    df["purchase_date"] = pd.to_datetime(df["purchase_date"])

    df["OrderMonth"] = df["purchase_date"].dt.to_period("M")
    df["CohortMonth"] = df.groupby("customer_id")["purchase_date"].transform("min").dt.to_period("M")

    df["CohortIndex"] = (
        (df["OrderMonth"].dt.year - df["CohortMonth"].dt.year) * 12 +
        (df["OrderMonth"].dt.month - df["CohortMonth"].dt.month) + 1
    )

    cohort_data = df.groupby(["CohortMonth", "CohortIndex"])["customer_id"].nunique().reset_index()

    cohort_pivot = cohort_data.pivot(
        index="CohortMonth",
        columns="CohortIndex",
        values="customer_id"
    )

    cohort_size = cohort_pivot.iloc[:, 0]

    retention = cohort_pivot.divide(cohort_size, axis=0)

    return retention.round(2)


def market_basket_analysis(df):
    basket = (
        df.groupby(["invoice_id", "product"])["quantity"]
        .sum()
        .unstack()
        .fillna(0)
    )

    basket = basket.applymap(lambda x: 1 if x > 0 else 0)

    frequent_items = apriori(basket, min_support=0.05, use_colnames=True)

    rules = association_rules(
        frequent_items,
        metric="lift",
        min_threshold=1
    )

    return rules[["antecedents", "consequents", "support", "confidence", "lift"]]