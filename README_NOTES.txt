Developer notes:
- To integrate a real LLM: replace ReportAgent.format_* with calls to an LLM (LangChain/OpenAI/HuggingFace/Ollama).
- To integrate vector DB: embed outage descriptions (sentence-transformers) and store in Chroma/FAISS.
- This scaffold keeps everything local so it's easy to run in a lab environment.
