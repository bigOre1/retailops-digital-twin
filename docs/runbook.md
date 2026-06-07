# Local Runbook

## 1. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows Git Bash:

```bash
source .venv/Scripts/activate
```

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

## 3. Generate synthetic data

```bash
PYTHONPATH=src python -m retailops.data_generator
```

## 4. Run tests

```bash
PYTHONPATH=src pytest
```

## 5. Run the dashboard

```bash
PYTHONPATH=src streamlit run src/retailops/dashboard/streamlit_app.py
```

## 6. Run the API

```bash
PYTHONPATH=src uvicorn retailops.api.main:app --reload
```

Then open:

```text
http://127.0.0.1:8000/docs
```
