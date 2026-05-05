# 🛍️ Customer Segmentation using RFM Analysis & K-Means

## 📌 Overview

This project implements an **AI-driven Customer Segmentation System** using **RFM (Recency, Frequency, Monetary) analysis** and **K-Means clustering**.

The goal is to group customers based on their purchasing behavior so businesses can:

* Identify high-value customers
* Improve marketing strategies
* Increase customer retention

The project also includes an **interactive Streamlit dashboard** for visualization.

---

## 🚀 Key Features

* 📊 RFM Analysis (Recency, Frequency, Monetary)
* 🤖 K-Means Clustering (4 customer segments)
* 📈 Interactive dashboard using Streamlit
* 📂 Upload custom dataset
* ⚡ Automatic column detection
* 📉 Data visualization (bar charts & scatter plots)

---

## 🧠 How It Works

```text
Raw E-commerce Data
        ↓
Data Cleaning & Preprocessing
        ↓
RFM Feature Engineering
        ↓
Standardization
        ↓
K-Means Clustering
        ↓
Customer Segments
        ↓
Visualization Dashboard
```

---

## 📁 Project Structure

```text
Customer-Segmentation/
│
├── ecommerce.csv              # Input dataset
├── app.py                     # ML processing script
├── streamlit_app.py           # Dashboard UI
├── customer_segments.csv      # Output file
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 🔹 1. Clone Repository

```bash
git clone https://github.com/PRIMODIALNYXAlpha/Customer-Segmentation.git
cd Customer-Segmentation
```

---

### 🔹 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 🔹 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

### 🔹 Step 1: Run ML Script

```bash
python app.py
```

👉 This will:

* Process dataset
* Perform clustering
* Generate:

```text
customer_segments.csv
```

---

### 🔹 Step 2: Run Dashboard

```bash
streamlit run streamlit_app.py
```

---

### 🔹 Step 3: Open in Browser

```text
http://localhost:8501
```

---

## 📊 Output

The system generates:

### 🎯 Customer Segments:

* **VIP** → High spenders, frequent buyers
* **Loyal** → Regular customers
* **At Risk** → Losing customers
* **Regular** → Average customers

---

## 📈 Visualizations

* 📊 Segment Distribution (Bar Chart)
* 📉 Frequency vs Monetary (Scatter Plot)
* 📉 Recency vs Monetary (Scatter Plot)

---

## 🧠 Technologies Used

* Python
* Pandas
* Scikit-learn
* Streamlit
* Matplotlib
* Seaborn
* Plotly

---

## 🔍 Key Concepts

* RFM Analysis
* Customer Segmentation
* K-Means Clustering
* Data Preprocessing
* Feature Scaling

---

## ⚠️ Notes

* Dataset should contain:

  * Customer ID
  * Order/Transaction ID
  * Date
  * Revenue OR Price + Quantity

* The system automatically detects columns.

---

## 🚀 Future Improvements

* 📊 Real-time dashboard filters
* 🤖 AI-based customer insights
* 🌐 Deployment (Streamlit Cloud)
* 📄 Export reports
* 🔐 User authentication

---

## 👨‍💻 Author

**Tarun SR**

---

## ⭐ Conclusion

This project demonstrates how machine learning can be used to extract meaningful business insights from raw data.

It helps businesses understand customer behavior and make data-driven decisions.

---

⭐ *If you like this project, give it a star!*
