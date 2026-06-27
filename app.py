import streamlit as st
import numpy as np
from groq import Groq
from sentence_transformers import SentenceTransformer
import faiss

from rag import read_pdf, split_text

st.set_page_config(
    page_title="Agentic RAG",
    layout="wide"
)
# =========================
# INIT
# =========================
client = Groq(api_key="GROQ_API_KEY")
model = SentenceTransformer("all-MiniLM-L6-v2")

if "chunks" not in st.session_state:
    st.session_state.chunks = None
if "db" not in st.session_state:
    st.session_state.db = None
if "messages" not in st.session_state:
    st.session_state.messages = []


# =========================
# LAYOUT SPLIT (30 / 70)
# =========================
left, right = st.columns([3, 7])


# =========================================================
# LEFT PANEL (30%) → PDF + CHUNKS
# =========================================================
with left:

    st.header("📄 Document Panel")

    pdf = st.file_uploader("Upload PDF", type=["pdf"])

    if pdf:
        text = read_pdf(pdf)
        chunks = split_text(text)

        vectors = model.encode(chunks).astype("float32")

        index = faiss.IndexFlatL2(vectors.shape[1])
        index.add(vectors)

        st.session_state.chunks = chunks
        st.session_state.db = index

        st.success(f"Loaded {len(chunks)} chunks")

    # Show chunks preview
    if st.session_state.chunks:
        st.subheader("📦 Chunks Preview")

        for i, chunk in enumerate(st.session_state.chunks[:10]):
            with st.expander(f"Chunk {i+1}"):
                st.write(chunk)


# =========================================================
# RIGHT PANEL (70%) → AGENTIC RAG
# =========================================================
with right:

    st.title("🤖 Agentic RAG Assistant")

    # =========================
    # CHAT HISTORY
    # =========================
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])


    # =========================
    # CHAT INPUT
    # =========================
    query = st.chat_input("Ask something about your document...")

    if query and st.session_state.db:

        st.session_state.messages.append({"role": "user", "content": query})

        # embed query
        q_vec = model.encode([query]).astype("float32")

        # search
        D, I = st.session_state.db.search(q_vec, k=3)

        chunks = [st.session_state.chunks[i] for i in I[0]]
        context = "\n\n".join(chunks)

        prompt = f"""
You are a helpful RAG assistant.

Context:
{context}

Question:
{query}
"""

        res = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )

        answer = res.choices[0].message.content

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

        with st.chat_message("assistant"):
            st.write(answer)


        # =========================
        # SOURCES
        # =========================
        with st.expander("📚 Sources (chunks used)"):
            for i, c in enumerate(chunks):
                st.write(f"Chunk {i+1}")
                st.write(c)