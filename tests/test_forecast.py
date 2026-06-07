import pandas as pd
from retailops.analytics.demand_forecast import forecast_hourly_demand, peak_hour_summary
def test_forecast_hourly_demand():
    df=pd.DataFrame({'weekday':['Monday','Monday','Tuesday','Tuesday'],'hour':[9,10,9,10],'customer_count':[30,50,40,60]})
    forecast=forecast_hourly_demand(df)
    assert set(forecast.columns)=={'hour','forecast_customers'} and len(forecast)==2
def test_peak_hour_summary():
    peak=peak_hour_summary(pd.DataFrame({'hour':[9,10],'forecast_customers':[35,55]}))
    assert peak['peak_hour']==10
