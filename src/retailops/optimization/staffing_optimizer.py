from __future__ import annotations
from dataclasses import asdict
import pandas as pd
from retailops.config import CostConfig, ServiceConfig
from retailops.simulation.checkout_simulation import run_scenario

def estimate_hourly_cost(cashiers:int,machines:int,cost_config:CostConfig)->float:
    return round(cashiers*cost_config.cashier_hourly_cost + machines*cost_config.self_checkout_hourly_cost,2)
def optimize_staffing(demand_per_hour:int,min_cashiers:int=1,max_cashiers:int=5,min_machines:int=2,max_machines:int=8,service_config:ServiceConfig|None=None,cost_config:CostConfig|None=None)->pd.DataFrame:
    service_config=service_config or ServiceConfig(); cost_config=cost_config or CostConfig(); rows=[]; seed=service_config.random_seed
    for c in range(min_cashiers,max_cashiers+1):
        for m in range(min_machines,max_machines+1):
            r=run_scenario(c,m,demand_per_hour,seed=seed); seed+=1; row=asdict(r); row['hourly_cost']=estimate_hourly_cost(c,m,cost_config); row['service_target_met']=(row['avg_wait_minutes']<=service_config.target_avg_wait_minutes and row['p90_wait_minutes']<=service_config.target_p90_wait_minutes); rows.append(row)
    return pd.DataFrame(rows).sort_values(by=['service_target_met','hourly_cost','avg_wait_minutes'],ascending=[False,True,True]).reset_index(drop=True)
def build_executive_summary(best_row:dict)->str:
    status='meets' if best_row['service_target_met'] else 'does not fully meet'
    return f"Recommended checkout configuration: {int(best_row['cashiers'])} cashier lane(s) and {int(best_row['self_checkout_machines'])} self-checkout machine(s). This configuration {status} the service target with an average wait time of {best_row['avg_wait_minutes']} minutes and a p90 wait time of {best_row['p90_wait_minutes']} minutes. Estimated operating cost is ${best_row['hourly_cost']:.2f} per hour. Cashier utilization is {best_row['cashier_utilization']}%, while self-checkout utilization is {best_row['self_checkout_utilization']}%."
