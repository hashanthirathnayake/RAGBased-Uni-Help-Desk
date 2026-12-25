import json

import faiss
import streamlit as st
from sentence_transformers import SentenceTransformer

import config


@st.cache_resource(show_spinner="Loading university documents...")
def load_store():
    index = faiss.read_index(str(config.INDEX_PATH))
    with open(config.CHUNKS_PATH, encoding="utf-8") as f:
        chunks = json.load(f)
    if index.ntotal != len(chunks):
        raise ValueError("index.faiss and chunks.json do not match. Rebuild both.")
    return SentenceTransformer(config.EMBEDDING_MODEL), index, chunks


def search(question):
    model, index, chunks = load_store()
    query = model.encode([question], normalize_embeddings=True).astype("float32")
    scores, ids = index.search(query, config.TOP_K)
    return [
        chunks[i]
        for score, i in zip(scores[0], ids[0])
        if i != -1 and score >= config.MIN_SCORE
    ]
