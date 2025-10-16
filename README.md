# Agent-Based Energy Demand and Supply Management Assistant

Short project scaffold for a capstone demonstrating multi-agent orchestration for energy demand & outage analysis.

## What's included
- `main.py` — Command-line runner (simple examples).
- `streamlit_app.py` — Lightweight Streamlit UI to ask natural-language-like queries.
- `agents/` — DataAgent, AnalysisAgent, ReportAgent (simple, local implementations).
- `data/` — sample CSV datasets (demand & outages).
- `requirements.txt` — Python dependencies.
- `README.md` — this file.

## Run (recommended)
1. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # on Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Run Streamlit UI:
   ```bash
   streamlit run streamlit_app.py
   ```
3. Or run CLI demo:
   ```bash
   python main.py
   ```

## Notes
- This scaffold uses local, deterministic logic for the agents so you can run it without large models or external vector DBs.
- Comments in code point where you can plug an LLM/vector DB (LangChain, ChromaDB, HuggingFace, Ollama, etc.).
