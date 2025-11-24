import pandas as pd
from prophet import Prophet
from ..app.db import get_session
from ..app.models import Expense
from ..app.crud import save_forecast
from .categorize import classify
import numpy as np
from datetime import timedelta

def generate_user_forecast(user_id: int, horizon_days: int = 30):
    """
    1) load expenses for user
    2) if uncategorized, run categorize.classify to assign (non-destructive)
    3) aggregate monthly totals and fit Prophet
    4) return JSON-serializable payload with forecast rows
    """
    session = get_session()
    try:
        # Load expenses into a DataFrame
        q = session.query(Expense).filter(Expense.user_id == user_id).order_by(Expense.date)
        df = pd.read_sql(q.statement, session.bind)
        if df.empty:
            return {"error": "no_expenses", "message": "User has no expenses to forecast"}

        # Auto-categorize rows missing category (demo: we won't update DB here)
        df['merchant_note'] = df['merchant'].fillna('') + ' ' + df['note'].fillna('')
        df['category_inferred'] = df.apply(lambda r: classify(r['merchant_note'])[0] if (pd.isna(r['category']) or r['category']==None) else r['category'], axis=1)

        # Aggregate daily totals (Prophet works with ds/y)
        df['date'] = pd.to_datetime(df['date'])
        daily = df.groupby(pd.Grouper(key='date', freq='D')).amount.sum().reset_index().rename(columns={'date':'ds','amount':'y'})
        # If daily has too many zeros, aggregate to months for stable forecast
        if daily['y'].count() < 60:  # not enough data points -> use monthly
            monthly = df.groupby(pd.Grouper(key='date', freq='M')).amount.sum().reset_index().rename(columns={'date':'ds','amount':'y'})
            series = monthly
            freq = 'M'
            periods = 1  # one month ahead
        else:
            series = daily
            freq = 'D'
            periods = horizon_days

        # If series too short, return error
        if len(series) < 6:
            return {"error": "insufficient_history", "message": "Need at least ~6 aggregated points for reliable forecast"}

        # Fit Prophet
        model = Prophet(yearly_seasonality=True, daily_seasonality=False, weekly_seasonality=False)
        model.fit(series)

        future = model.make_future_dataframe(periods=periods, freq=freq)
        forecast = model.predict(future)

        # Select only future rows
        future_rows = forecast[forecast['ds'] > series['ds'].max()].copy()
        # prepare payload (convert timestamps to isoformat strings)
        payload = {
            "model": "prophet",
            "horizon_days": horizon_days,
            "generated_at": pd.Timestamp.now().isoformat(),
            "series_freq": freq,
            "history_last_date": series['ds'].max().isoformat(),
            "forecast": future_rows[['ds','yhat','yhat_lower','yhat_upper']].assign(ds=lambda d: d['ds'].dt.strftime('%Y-%m-%d')).to_dict(orient='records'),
            "category_counts": df.groupby('category_inferred').amount.sum().to_dict()
        }
        return payload

    finally:
        session.close()
