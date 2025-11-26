# 🔮 Hyperlocal Demand & Revenue Planner

### 🚀 Overview
A strategic decision-support system designed for **Quick Commerce Central Ops & Growth teams**. It moves beyond simple forecasting by integrating **Financial Risk Modeling** (Revenue at Risk) and **Growth Experimentation** (A/B Testing) into a unified dashboard.

**Live Demo:** [Insert Netlify/Streamlit Link Here if deployed]

---

### 💼 Business Value
* **Prevent Revenue Loss:** Quantifies the exact financial impact (₹) of potential stockouts, triggering automated high-confidence replenishment.
* **Optimize Growth:** Statistical validation engine for pricing/UI experiments, ensuring only profitable campaigns are scaled.
* **Dynamic Planning:** Shifts from static Excel planning to a live, machine-learning-driven forecasting model.

---

### 🛠️ Technical Architecture
* **Forecasting Engine:** **Facebook Prophet** with custom regressors (Promotions, Seasonality) trained on real-world retail data (Corporación Favorita).
* **Hybrid Data Layer:** A custom ETL pipeline that fuses real historical sales data with simulated operational metrics (Inventory levels, A/B test groups).
* **Financial Logic:** Python-based risk calculator computing potential margin loss based on live stock levels vs. predicted demand.
* **Interactive Dashboard:** **Streamlit** interface with **Plotly** visualizations for granular demand analysis.

### ⚡ Key Features
1.  **Live Data Injection:** Sidebar module to simulate real-time sales data ingestion and instant model retraining.
2.  **Scenario Planning:** Interactive sliders to simulate price drops and predict lift in sales volume.
3.  **Automated Alerts:** "Revenue at Risk" triggers that flag critical stockouts before they happen.

---

### 💻 Tech Stack
* **Core:** Python 3.9+, Streamlit
* **ML/Stats:** Prophet, Scipy (T-Tests)
* **Data:** Pandas, NumPy
* **Visualization:** Plotly Express

### 🏃‍♂️ How to Run
1.  Install dependencies: `pip install pandas prophet streamlit plotly scipy`
2.  Run ETL pipeline: `python etl.py`
3.  Launch Dashboard: `streamlit run app.py`
