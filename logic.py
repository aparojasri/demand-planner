from prophet import Prophet
from scipy import stats
import pandas as pd

def get_forecast():
    # Load the Live/Hybrid Data
    df = pd.read_csv('platform_data.csv')
    
    # Prophet Model with Real Regressor (Promotions drive sales)
    model = Prophet(daily_seasonality=True)
    model.add_regressor('promo_active')
    
    model.fit(df)
    
    # Predict Next 30 Days
    future = model.make_future_dataframe(periods=30)
    # Assume average promotion activity for future
    future['promo_active'] = df['promo_active'].mean()
    
    forecast = model.predict(future)
    return forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(45)

def calculate_financial_risk(forecast_qty, current_stock, avg_margin=30):
    """
    Calculates potential money lost if we stock out.
    """
    shortage = max(0, forecast_qty - current_stock)
    potential_revenue_loss = shortage * 100 # Assuming ₹100 avg price
    potential_profit_loss = shortage * avg_margin
    
    return int(potential_revenue_loss), int(potential_profit_loss)

def analyze_ab_test(df):
    """
    Calculates Lift and P-Value for Growth Experiments.
    """
    control = df[df['experiment_group'] == 'Control']['y']
    variant = df[df['experiment_group'] == 'Variant']['y']
    
    t_stat, p_value = stats.ttest_ind(control, variant)
    # Calculate Lift %
    lift = ((variant.mean() - control.mean()) / control.mean()) * 100
    
    return {
        "lift": round(lift, 2),
        "p_value": round(p_value, 4),
        "significant": p_value < 0.05
    }

def replenishment_optimizer(forecast_qty, current_stock):
    """
    Calculates order quantity based on Warehouse constraints.
    """
    MAX_CAPACITY = 4000
    needed = forecast_qty - current_stock
    # Logic: Fill demand but do not overflow warehouse
    order_qty = max(0, min(needed, MAX_CAPACITY - current_stock))
    return int(order_qty)