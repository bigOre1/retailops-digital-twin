from __future__ import annotations
import pandas as pd

def forecast_hourly_demand(hourly_demand:pd.DataFrame)->pd.DataFrame:
    required={'weekday','hour','customer_count'}; missing=required-set(hourly_demand.columns)
    if missing: raise ValueError(f'Missing required columns: {missing}')
    forecast=hourly_demand.groupby('hour',as_index=False)['customer_count'].mean().rename(columns={'customer_count':'forecast_customers'})
    forecast['forecast_customers']=forecast['forecast_customers'].round().astype(int)
    return forecast

def peak_hour_summary(forecast:pd.DataFrame)->dict:
    row=forecast.sort_values('forecast_customers',ascending=False).iloc[0]
    return {'peak_hour':int(row['hour']),'forecast_customers':int(row['forecast_customers'])}
