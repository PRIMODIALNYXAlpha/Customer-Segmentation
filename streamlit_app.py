import streamlit as st
import pandas as pd
import datetime
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import plotly.express as px

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(page_title="E-Commerce AI", layout="wide")

st.title("🛍️ E-Commerce Customer Segmentation Dashboard")

# ==============================
# LOAD DEFAULT DATA
# ==============================
try:
    df = pd.read_csv("ecommerce.csv")
    st.success("Default dataset loaded ✅")
except:
    df = None

# Upload option
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

# ==============================
# MAIN LOGIC
# ==============================
if df is not None:

    # Clean columns
    df.columns = df.columns.str.lower().str.strip()

    st.subheader("📊 Dataset Preview")
    st.dataframe(df.head())

    # --------------------------
    # AUTO DETECT COLUMNS
    # --------------------------
    date_col = [col for col in df.columns if "date" in col][0]
    customer_col = [col for col in df.columns if "customer" in col][0]
    order_col = [col for col in df.columns if "order" in col or "transaction" in col][0]

    # --------------------------
    # REVENUE
    # --------------------------
    if "revenue" in df.columns:
        df["totalspent"] = df["revenue"]
    else:
        df["totalspent"] = df["price"] * df["quantity"]

    # --------------------------
    # DATE CLEANING
    # --------------------------
    df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
    df[date_col] = df[date_col].ffill()

    # --------------------------
    # RFM CALCULATION
    # --------------------------
    latest_date = df[date_col].max() + datetime.timedelta(days=1)

    rfm = df.groupby(customer_col).agg({
        date_col: lambda x: (latest_date - x.max()).days,
        order_col: 'count',
        'totalspent': 'sum'
    })

    rfm.columns = ['Recency', 'Frequency', 'Monetary']

    # --------------------------
    # KMEANS
    # --------------------------
    scaler = StandardScaler()
    rfm_scaled = scaler.fit_transform(rfm)

    kmeans = KMeans(n_clusters=4, random_state=42)
    rfm['Cluster'] = kmeans.fit_predict(rfm_scaled)

    # --------------------------
    # LABELS
    # --------------------------
    labels = ["VIP", "Loyal", "At Risk", "Regular"]
    rfm["Segment"] = rfm["Cluster"].apply(lambda x: labels[x])

    st.subheader("🎯 Customer Segments")
    st.dataframe(rfm)

    # ==============================
    # VISUALS
    # ==============================
    col1, col2 = st.columns(2)

    # 🔥 FIXED BAR CHART
    with col1:
        seg_counts = rfm['Segment'].value_counts().reset_index()
        seg_counts.columns = ['Segment', 'Count']

        fig1 = px.bar(
            seg_counts,
            x='Segment',
            y='Count',
            color='Segment',
            title="Segment Distribution"
        )
        st.plotly_chart(fig1, width='stretch')

    # SCATTER
    with col2:
        fig2 = px.scatter(
            rfm,
            x="Frequency",
            y="Monetary",
            color="Segment",
            size="Monetary",
            title="Customer Segmentation"
        )
        st.plotly_chart(fig2, width='stretch')

else:
    st.warning("⚠️ Upload a CSV file or ensure ecommerce.csv exists.")
