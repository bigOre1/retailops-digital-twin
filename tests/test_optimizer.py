from retailops.optimization.staffing_optimizer import optimize_staffing, build_executive_summary
def test_optimizer_returns_ranked_results():
    df=optimize_staffing(demand_per_hour=60,max_cashiers=3,max_machines=4)
    assert not df.empty and 'hourly_cost' in df.columns and 'service_target_met' in df.columns
def test_executive_summary_contains_recommendation():
    df=optimize_staffing(demand_per_hour=60,max_cashiers=3,max_machines=4)
    assert 'Recommended checkout configuration' in build_executive_summary(df.iloc[0].to_dict())
