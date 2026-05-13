# AI Research Learning Lab

Laboratório local de investigação, RAG fallback, flashcards, quizzes, knowledge map e aprendizagem adaptativa.

## Stack

Python, Streamlit, SQLite, DuckDB, pandas, Polars, Plotly, scikit-learn, pytest and optional local Ollama.

## Install

```bash
cd AI_Research_Learning_Lab
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

## Local AI

The project works without paid APIs. If Ollama is running locally, the assistant modules can use it. Otherwise they return deterministic local fallback guidance.

## Portfolio

Open `portfolio_site/index.html` for the static portfolio page.

## Tests

```bash
pytest
```
