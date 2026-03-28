import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from analytics import cohort_analysis

df = pd.read_csv("data/retail_customers.csv")

retention = cohort_analysis(df)

plt.figure(figsize=(10, 6))
sns.heatmap(retention, annot=True)
plt.title("Customer Retention Cohort Analysis")
plt.show()