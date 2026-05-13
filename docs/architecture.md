# AI Research Learning Lab Architecture

Local-first project with SQLite for state, DuckDB for analytics marts, Streamlit for the app, optional Ollama for local AI, and HTML portfolio documentation.

```mermaid
flowchart TD
  A[Synthetic or Local Inputs] --> B[SQLite State]
  A --> C[DuckDB Analytics]
  C --> D[ML and Recommendations]
  B --> D
  D --> E[Streamlit App]
  E --> F[Portfolio Story]
```
