# University Help Desk

A RAG chatbot that answers questions from university policy documents.

## Run locally
1. `pip install -r requirements.txt`
2. Create `.streamlit/secrets.toml` containing `GROQ_API_KEY = "your-key"`
3. `streamlit run app.py`

## Deploy on Streamlit Cloud
Push to a private GitHub repo, create an app with `app.py` as the main file,
and add `GROQ_API_KEY` under Secrets.

## Update documents
Rebuild `index.faiss` and `chunks.json` in Colab and replace them in `vector_store/`.
