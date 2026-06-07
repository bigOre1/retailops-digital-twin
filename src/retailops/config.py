from dataclasses import dataclass

@dataclass(frozen=True)
class CostConfig:
    cashier_hourly_cost: float = 18.50
    self_checkout_hourly_cost: float = 4.25
    customer_wait_penalty_per_minute: float = 0.15

@dataclass(frozen=True)
class ServiceConfig:
    target_avg_wait_minutes: float = 5.0
    target_p90_wait_minutes: float = 9.0
    simulation_minutes: int = 480
    random_seed: int = 42
