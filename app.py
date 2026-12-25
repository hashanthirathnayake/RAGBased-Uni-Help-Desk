import streamlit as st

import config
from llm import ask_llm
from rag import search

st.set_page_config(page_title="University Help Desk", page_icon="🎓")
st.title("🎓University Help Desk")
st.caption("Ask about attendance, fees, exams, the library or the hostel.")


def show(message):
    with st.chat_message(message["role"]):
        st.markdown(message["text"].replace("$", "\\$"))
        if message.get("sources"):
            st.caption("Source: " + "; ".join(message["sources"]))


def answer(question):
    chunks = search(question)
    if not chunks:
        return config.NOT_FOUND, []
    text = ask_llm(question, chunks)
    if "couldn't find this in the university documents" in text.replace("’", "'"):
        return config.NOT_FOUND, []
    sources = []
    for c in chunks:
        label = c["source"] + (f" (page {c['page']})" if "page" in c else "")
        if label not in sources:
            sources.append(label)
    return text, sources


st.session_state.setdefault("messages", [])
for message in st.session_state.messages:
    show(message)

if question := st.chat_input("Type your question", max_chars=500):
    user_message = {"role": "user", "text": question}
    show(user_message)
    try:
        with st.spinner("Searching the documents..."):
            text, sources = answer(question)
    except Exception as error:
        print("Error:", error)   # visible in Streamlit Cloud logs
        st.error("The help desk couldn't answer right now. Please try again shortly.")
    else:
        reply = {"role": "assistant", "text": text, "sources": sources}
        show(reply)
        st.session_state.messages += [user_message, reply]
