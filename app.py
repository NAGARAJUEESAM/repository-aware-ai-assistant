import streamlit as st
import chromadb
import ollama
import os

from sentence_transformers import SentenceTransformer
from scripts.impact_analysis import analyze_impact

# -----------------------------------------
# Page Config
# -----------------------------------------

st.set_page_config(
    page_title="Repository AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------------------
# Setup
# -----------------------------------------

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

model = load_model()

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    "repository"
)

# -----------------------------------------
# Sidebar
# -----------------------------------------

with st.sidebar:

    st.title("🤖 Repository AI")

    st.markdown("---")

    st.markdown("""
### Features

✅ Repository Q&A

✅ Impact Analysis

✅ General Chat

✅ RAG Search

✅ Qwen 3

✅ ChromaDB
""")

    st.markdown("---")

    st.info(
        "Ask repository questions, impact analysis, or general questions."
    )

# -----------------------------------------
# Session State
# -----------------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []

# -----------------------------------------
# Title
# -----------------------------------------

st.title("🚀 Repository Aware AI Assistant")

st.caption(
    "Qwen + Ollama + ChromaDB + RAG"
)

# -----------------------------------------
# Display Chat History
# -----------------------------------------

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.markdown(msg["content"])

# -----------------------------------------
# User Input
# -----------------------------------------

question = st.chat_input(
    "Ask anything..."
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):

        st.markdown(question)

    # -------------------------------------
    # Intent Detection
    # -------------------------------------

    intent_response = ollama.chat(
        model="qwen3:8b",
        messages=[
            {
                "role": "user",
                "content": f"""
Classify the question.

Return ONLY one:

REPOSITORY_QA
IMPACT_ANALYSIS
GENERAL_CHAT

Question:

{question}
"""
            }
        ]
    )

    intent = (
        intent_response["message"]["content"]
        .strip()
        .upper()
    )

    answer = ""

    # =====================================
    # IMPACT ANALYSIS
    # =====================================

    if "IMPACT" in intent:

        class_response = ollama.chat(
            model="qwen3:8b",
            messages=[
                {
                    "role": "user",
                    "content": f"""
Extract only the class name.

Question:

{question}

Example:

Student
"""
                }
            ]
        )

        class_name = (
            class_response["message"]["content"]
            .strip()
            .replace(".java", "")
        )

        impacted = analyze_impact(
            class_name
        )

        if not impacted:

            answer = (
                f"No impacted files found "
                f"for {class_name}"
            )

        else:

            impact_context = "\n".join(
                impacted
            )

            response = ollama.chat(
                model="qwen3:8b",
                messages=[
                    {
                        "role": "user",
                        "content": f"""
Modified Class:

{class_name}.java

Impacted Files:

{impact_context}

Provide:

1. Impact Summary

2. Risks

3. Recommended Tests
"""
                    }
                ]
            )

            answer = response[
                "message"
            ]["content"]

    # =====================================
    # REPOSITORY QA
    # =====================================

    elif "REPOSITORY" in intent:

        embedding = model.encode(
            question
        ).tolist()

        results = collection.query(
            query_embeddings=[
                embedding
            ],
            n_results=5
        )

        docs = results["documents"][0]
        metas = results["metadatas"][0]

        context = ""

        sources = []

        for doc, meta in zip(
            docs,
            metas
        ):

            sources.append(
                os.path.basename(
                    meta["file"]
                )
            )

            context += f"""
FILE:
{meta['file']}

{doc}

====================================
"""

        response = ollama.chat(
            model="qwen3:8b",
            messages=[
                {
                    "role": "user",
                    "content": f"""
Repository Context:

{context}

Question:

{question}
"""
                }
            ]
        )

        answer = (
            response["message"]["content"]
            + "\n\n---\n### Sources\n"
            + "\n".join(
                f"- {s}"
                for s in sources
            )
        )

    # =====================================
    # GENERAL CHAT
    # =====================================

    else:

        response = ollama.chat(
            model="qwen3:8b",
            messages=[
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        answer = response[
            "message"
        ]["content"]

    # -------------------------------------
    # Display Assistant
    # -------------------------------------

    with st.chat_message(
        "assistant"
    ):

        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )