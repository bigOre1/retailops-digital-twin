# RetailOps Digital Twin: Checkout Staffing Decision-Support Optimizer

A professional analytics and simulation project that helps retail operations teams decide how many cashier lanes and self-checkout machines to open during different demand periods.

Built as a portfolio project by **Oreoluwa Atobatele**.

## Why This Project Stands Out

Most analytics portfolios stop at charts. This project goes further by building a small decision-support system that can:

- Generate realistic grocery checkout demand data
- Estimate hourly customer arrivals using historical averages
- Simulate cashier and self-checkout operations
- Test multiple staffing scenarios
- Recommend the lowest-cost configuration that still meets service targets
- Produce executive-style AI-assisted operational summaries
- Expose results through both a dashboard and API

## Business Problem

Retail stores must balance customer experience and labor cost. Too many cashiers increase labor cost. Too few cashiers create long lines and poor customer satisfaction. Self-checkout machines can improve throughput, but only when customer routing and staffing are managed well.

**Core question:** Given customer demand, labor cost, and service-level targets, what checkout staffing configuration should a store use?

## Architecture

```text
retailops-digital-twin/
├── README.md
├── app.py
├── requirements.txt
├── Dockerfile
├── data/
├── notebooks/
├── src/retailops/
│   ├── data_generator.py
│   ├── analytics/demand_forecast.py
│   ├── simulation/checkout_simulation.py
│   ├── optimization/staffing_optimizer.py
│   ├── dashboard/streamlit_app.py
│   └── api/main.py
├── tests/
└── docs/
```

## Features

### Baseline Hourly Demand Estimation
Estimates hourly checkout demand from synthetic transaction data using explainable aggregation.

### Discrete-Event Simulation
Models customer arrivals, cashier queues, self-checkout queues, service times, wait times, throughput, and utilization.

### Staffing Optimization
Tests cashier/self-checkout combinations and recommends the lowest-cost setup that meets service targets.

### Rule-Based Executive Summary Generator
Generates a deterministic executive-style business recommendation from simulation results. This demonstrates GenAI-style reporting without requiring paid API keys.

### Dashboard and API
Includes a Streamlit dashboard and FastAPI endpoint for scenario testing.

## Quick Start

```bash
git clone https://github.com/<your-username>/retailops-digital-twin.git
cd retailops-digital-twin
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m retailops.data_generator
pytest
streamlit run src/retailops/dashboard/streamlit_app.py
```

Run API:

```bash
uvicorn retailops.api.main:app --reload
```

## Skills Demonstrated

Python, Pandas, SimPy, FastAPI, Streamlit, Pytest, Docker, GitHub Actions, data simulation, forecasting, queueing systems, optimization, dashboarding, and decision-support analytics.


---

## Limitations and Future Improvements

- The current demand layer uses historical hourly averages as a baseline demand estimate. It is intentionally explainable and lightweight.
- The executive summary generator is rule-based/template-based, not connected to a live LLM.
- The dataset is synthetic and designed for portfolio demonstration.
- Future improvements could include Prophet, ARIMA, or machine-learning forecasting; real POS data integration; an LLM-powered reporting layer; and more advanced optimization methods.

---

## Interview Talking Points

- The demand component is a baseline hourly estimate using historical averages, not a complex time-series model.
- The simulation is the core technical component. It models customer arrivals, queues, service time, checkout routing, throughput, wait time, and utilization.
- The optimizer runs multiple staffing scenarios and ranks them by service-target compliance and hourly operating cost.
- The executive summary is currently rule-based so the project can run locally without paid API keys.

## Disclaimer

This is a synthetic academic and portfolio project. It is not affiliated with any grocery retailer.
