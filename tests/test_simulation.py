from retailops.simulation.checkout_simulation import run_scenario
def test_simulation_returns_valid_result():
    r=run_scenario(cashiers=2,self_checkout_machines=4,demand_per_hour=70)
    assert r.throughput>0 and r.avg_wait_minutes>=0
    assert 0<=r.cashier_utilization<=100 and 0<=r.self_checkout_utilization<=100
