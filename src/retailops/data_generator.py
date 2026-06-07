from __future__ import annotations
from pathlib import Path
from datetime import datetime, timedelta
import random, numpy as np, pandas as pd
ROOT=Path(__file__).resolve().parents[2]
def demand_multiplier(hour:int)->float:
    if 7<=hour<=9: return .75
    if 10<=hour<=12: return 1.10
    if 13<=hour<=16: return .95
    if 17<=hour<=19: return 1.45
    if 20<=hour<=21: return .85
    return .45
def generate_synthetic_events(days:int=21, seed:int=42)->pd.DataFrame:
    random.seed(seed); np.random.seed(seed); rows=[]; cid=1; start=datetime(2026,1,1,7,0,0)
    for day in range(days):
        d=start+timedelta(days=day); wf=1.25 if d.weekday() in [5,6] else 1.0
        for hour in range(7,22):
            for _ in range(np.random.poisson(34*demand_multiplier(hour)*wf)):
                ts=d.replace(hour=hour, minute=random.randint(0,59), second=random.randint(0,59))
                basket=max(1,int(np.random.gamma(3.0,7.0)))
                ctype='self_checkout' if basket<=20 and random.random()<.68 else 'cashier'
                rows.append({'customer_id':cid,'timestamp':ts,'hour':hour,'weekday':d.strftime('%A'),'basket_size':basket,'checkout_type':ctype}); cid+=1
    return pd.DataFrame(rows).sort_values('timestamp')
def build_hourly_demand(events:pd.DataFrame)->pd.DataFrame:
    return events.groupby(['weekday','hour']).size().reset_index(name='customer_count')
def main():
    raw=ROOT/'data/raw'; proc=ROOT/'data/processed'; raw.mkdir(parents=True,exist_ok=True); proc.mkdir(parents=True,exist_ok=True)
    events=generate_synthetic_events(); hourly=build_hourly_demand(events)
    events.to_csv(raw/'synthetic_checkout_events.csv',index=False); hourly.to_csv(proc/'hourly_demand.csv',index=False)
    print(f'Generated {len(events):,} synthetic events')
if __name__=='__main__': main()
