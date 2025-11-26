import streamlit as st
import pandas as pd
import plotly.express as px
from logic import get_forecast, analyze_ab_test, replenishment_optimizer, calculate_financial_risk

st.set_page_config(layout="wide", page_title="Hyperlocal Ops Platform")

# Load Data
try:
    df = pd.read_csv('platform_data.csv')
    df['ds'] = pd.to_datetime(df['ds'])
except FileNotFoundError:
    st.error("⚠️ Data not found. Please run 'python etl.py' first.")
    st.stop()

# --- SIDEBAR: LIVE DATA SIMULATION ---
st.sidebar.title("🚀 Ops Control Tower")
role = st.sidebar.radio("Select Module:", ["Regional Ops (Forecast)", "Central Ops (Inventory)", "Growth (Experiments)"])

st.sidebar.divider()
with st.sidebar.expander("🔴 Simulate Live Data Feed"):
    st.write("**Inject Real-Time Sales:**")
    new_date = st.date_input("Date", value=pd.to_datetime("today"))
    new_sales = st.number_input("Sales Volume", value=1200)
    new_promo = st.checkbox("Is Promo Active?", value=True)
    
    if st.button("Ingest Data & Retrain"):
        # Create new row with dummy values for derived columns
        new_row = pd.DataFrame({
            'ds': [pd.to_datetime(new_date)],
            'y': [new_sales],
            'promo_active': [1 if new_promo else 0],
            'inventory_level': [1000], # Placeholder
            'experiment_group': ['Control'],
            'visitors': [int(new_sales * 1.2)],
            'conversions': [1],
            'price': [100],
            'cost': [70]
        })
        # Append and Save
        df_updated = pd.concat([df, new_row], ignore_index=True)
        df_updated.to_csv('platform_data.csv', index=False)
        st.success("✅ Data Ingested. Retraining Model...")
        st.rerun()

# --- MODULE 1: REGIONAL OPS (Forecasting) ---
if role == "Regional Ops (Forecast)":
    st.title("📈 Demand & Revenue Forecasting")
    st.markdown("**Hub:** Indiranagar | **Model:** Prophet (Seasonality + Promo Regressors)")
    
    if st.button("Run Forecast Engine"):
        with st.spinner("Processing Historical Trends..."):
            forecast = get_forecast()
        
        # Financial Projection
        total_predicted_sales = forecast.tail(30)['yhat'].sum()
        projected_revenue = total_predicted_sales * 100 # Avg price ₹100
        
        # Visual: Demand Curve
        fig = px.line(forecast, x='ds', y='yhat', title='<b>Projected Sales Volume (Next 30 Days)</b>', markers=True)
        fig.add_vline(x=pd.Timestamp.now().timestamp() * 1000, line_dash="dash", line_color="red", annotation_text="Today")
        fig.update_layout(template="plotly_white", xaxis_title="Date", yaxis_title="Units Sold")
        st.plotly_chart(fig, use_container_width=True)
        
        # Insight
        st.info(f"💰 **Projected Monthly Revenue:** ₹{int(projected_revenue):,}")
        if forecast.iloc[-1]['yhat'] > 1000:
             st.warning("🔥 **High Demand Alert:** Upcoming spike detected. Align extra delivery partners.")

# --- MODULE 2: CENTRAL OPS (Inventory & Money) ---
elif role == "Central Ops (Inventory)":
    st.title("📦 Inventory Optimization")
    
    latest_stock = df['inventory_level'].iloc[-1]
    forecast_val = 3500 # Simulated Demand for next cycle
    
    # Financial Risk Calculation
    rev_loss, profit_loss = calculate_financial_risk(forecast_val, latest_stock)
    
    c1, c2, c3 = st.columns(3)
    c1.metric("Current Stock", f"{latest_stock} Units")
    c2.metric("Predicted Demand", f"{forecast_val} Units")
    # The Killer Metric for Interviews
    c3.metric("Revenue at Risk", f"₹{rev_loss}", "Potential Loss", delta_color="inverse")
    
    st.divider()
    
    # Recommendation Engine
    rec_order = replenishment_optimizer(forecast_val, latest_stock)
    
    col1, col2 = st.columns([2, 1])
    with col1:
        if rev_loss > 0:
            st.error(f"🚨 **CRITICAL:** Potential loss of ₹{profit_loss} margin detected.")
            st.info(f"🤖 **AI Recommendation:** Immediate PO for {rec_order} units required.")
        else:
            st.success("✅ Stock Levels Healthy. No immediate action needed.")
            
    with col2:
        st.write("**Manager Decision**")
        decision = st.radio("Action:", ["Approve PO", "Modify Qty", "Reject"], label_visibility="collapsed")
        if decision == "Approve PO":
            st.success(f"✅ PO Generated for {rec_order} units.")

# --- MODULE 3: GROWTH (Experiments) ---
elif role == "Growth (Experiments)":
    st.title("🧪 Growth Experiment Engine")
    st.markdown("**Active Experiment:** `Free_Delivery_Threshold_99` vs `Control`")
    
    results = analyze_ab_test(df)
    
    m1, m2 = st.columns(2)
    m1.metric("Sales Lift (Variant)", f"{results['lift']}%", delta="Positive")
    m2.metric("Statistical Significance (P-Value)", results['p_value'])
    
    st.subheader("Scenario Planning")
    # What-If Analysis
    discount = st.slider("Simulate Price Drop (%)", 0, 50, 10)
    projected_uplift = results['lift'] * (discount / 10) # Linear simulation
    st.write(f"Predicted Uplift with {discount}% discount: **{projected_uplift:.1f}%**")
    
    st.divider()
    if results['significant']:
        st.success("✅ Experiment Validated. Recommendation: Scale to 100% users.")
    else:
        st.warning("⚠️ Results Inconclusive. Continue Testing.")