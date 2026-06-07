# Technical Design

## Components

1. Data generator creates synthetic customer events.
2. Demand forecast estimates hourly customers.
3. SimPy simulation models checkout queues and service resources.
4. Optimizer ranks staffing scenarios by service target and cost.
5. Streamlit dashboard supports interactive scenario testing.
6. FastAPI exposes the optimizer through an API.

## Default Targets

- Average wait <= 5 minutes
- P90 wait <= 9 minutes
