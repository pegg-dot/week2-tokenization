# Week 2: Tokenizer Explorer

FastAPI + Streamlit tokenizer explorer with token budget reporting, regression tests for weird splits, and metrics.

## Quickstart

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run API:

```bash
./run_api.sh
```

Run UI (new terminal tab):

```bash
./run_ui.sh
```

Open:

* API docs: [http://127.0.0.1:8001/docs](http://127.0.0.1:8001/docs)
* UI: [http://localhost:8502](http://localhost:8502)

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check |
| `/tokenize` | POST | Tokenize text, returns IDs + token text |
| `/budget_report` | POST | Token counts + stats for multiple prompts |

## Tests

```bash
pytest -q
```

## Project Structure

```
week2-tokenization/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI routes
│   ├── schemas.py       # Pydantic models
│   └── tokenize.py      # tiktoken helpers
├── ui/
│   └── app.py           # Streamlit UI
├── tests/
│   ├── test_tokenize.py
│   └── test_budget.py
├── data/
│   ├── weird_splits.json
│   └── prompts_sample.txt
├── scripts/
│   └── make_metrics.py
├── requirements.txt
├── pytest.ini
├── run_api.sh
└── run_ui.sh
```

## Features

- Token text chips with hover tooltips showing token IDs
- Budget report with avg/median/p95/max stats
- Regression tests for tokenization edge cases
- Clean Airbnb-ish UI design
