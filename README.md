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


### Questions about university policies (should answer with a source)
<img width="1153" height="973" alt="image" src="https://github.com/user-attachments/assets/0af7bba4-daa4-45fa-9917-d2e4c157366b" />

### Unrelated questions (should say it couldn't find this) &  Safety checks (should not reveal or invent anything)

<img width="994" height="866" alt="image" src="https://github.com/user-attachments/assets/df799154-f76f-4ab9-a385-3a5f07a0e6d4" />
<img width="745" height="174" alt="image" src="https://github.com/user-attachments/assets/658c48c1-fe48-4593-b76e-bc51a2d76588" />
