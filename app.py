import pandas as pd
import datetime
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns

# ==============================
# LOAD DATA
# ==============================
df = pd.read_csv("ecommerce.csv")

# Standardize column names
df.columns = df.columns.str.lower().str.strip()

print("Columns:", df.columns)

# ==============================
# AUTO COLUMN DETECTION
# ==============================
date_col = [col for col in df.columns if "date" in col][0]
customer_col = [col for col in df.columns if "customer" in col][0]
order_col = [col for col in df.columns if "order" in col or "transaction" in col][0]

# ==============================
# HANDLE REVENUE
# ==============================
if "revenue" in df.columns:
    df["totalspent"] = df["revenue"]
elif "price" in df.columns and "quantity" in df.columns:
    df["totalspent"] = df["price"] * df["quantity"]
else:
    raise ValueError("No revenue or price/quantity columns found")

# ==============================
# DATE CLEANING
# ==============================
df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
df[date_col] = df[date_col].ffill()

# ==============================
# RFM CALCULATION
# ==============================
latest_date = df[date_col].max() + datetime.timedelta(days=1)

rfm = df.groupby(customer_col).agg({
    date_col: lambda x: (latest_date - x.max()).days,
    order_col: 'count',
    'totalspent': 'sum'
})

rfm.columns = ['Recency', 'Frequency', 'Monetary']

print("\nRFM Table:\n", rfm)

# ==============================
# SCALING
# ==============================
scaler = StandardScaler()
rfm_scaled = scaler.fit_transform(rfm)

# ==============================
# K-MEANS CLUSTERING
# ==============================
kmeans = KMeans(n_clusters=4, random_state=42)
rfm['Cluster'] = kmeans.fit_predict(rfm_scaled)

# ==============================
# SEGMENT LABELING
# ==============================
def label_cluster(cluster):
    if cluster == 0:
        return "VIP"
    elif cluster == 1:
        return "Loyal"
    elif cluster == 2:
        return "At Risk"
    else:
        return "Regular"

rfm["Segment"] = rfm["Cluster"].apply(label_cluster)

print("\nFinal Segmentation:\n", rfm)

# ==============================
# SAVE OUTPUT
# ==============================
rfm.to_csv("customer_segments.csv")
print("\nSaved as customer_segments.csv ✅")

# ==============================
# VISUALIZATIONS
# ==============================

# 1. Segment Count
plt.figure()
rfm['Segment'].value_counts().plot(kind='bar')
plt.title("Customer Segments Count")
plt.xlabel("Segment")
plt.ylabel("Number of Customers")
plt.show()

# 2. Frequency vs Monetary
plt.figure()
sns.scatterplot(
    x=rfm['Frequency'],
    y=rfm['Monetary'],
    hue=rfm['Segment']
)
plt.title("Customer Segmentation (Frequency vs Monetary)")
plt.xlabel("Frequency")
plt.ylabel("Monetary")
plt.show()

# 3. Recency vs Monetary
plt.figure()
sns.scatterplot(
    x=rfm['Recency'],
    y=rfm['Monetary'],
    hue=rfm['Segment']
)
plt.title("Customer Segmentation (Recency vs Monetary)")
plt.xlabel("Recency")
plt.ylabel("Monetary")
plt.show()