import os
import chromadb
import ollama

from sentence_transformers import SentenceTransformer
from impact_analysis import analyze_impact

# ------------------------------------------------
# Setup
# ------------------------------------------------

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    "repository"
)

messages = [
    {
        "role": "system",
        "content": """
You are a repository-aware software assistant.
"""
    }
]

print("🚀 Repository Assistant Started")
print("Type exit to quit\n")

# ------------------------------------------------
# Main Loop
# ------------------------------------------------

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    # --------------------------------------------
    # Intent Detection
    # --------------------------------------------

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

    print(f"\nIntent: {intent}")

    # --------------------------------------------
    # IMPACT ANALYSIS
    # --------------------------------------------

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

Example output:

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

            print(
                "\nNo impacted files found.\n"
            )

            continue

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

        print(
            "\n🤖 Impact Analysis:\n"
        )

        print(
            response["message"]["content"]
        )

        print(
            "\n" + "=" * 80 + "\n"
        )

        continue

    # --------------------------------------------
    # REPOSITORY QA
    # --------------------------------------------

    if "REPOSITORY" in intent:

        embedding = model.encode(
            question
        ).tolist()

        results = collection.query(
            query_embeddings=[
                embedding
            ],
            n_results=5
        )

        context = ""

        docs = results["documents"][0]
        metas = results["metadatas"][0]

        print(
            "\n📂 Sources:\n"
        )

        for meta in metas:

            print(
                f"- {os.path.basename(meta['file'])}"
            )

        for doc, meta in zip(
            docs,
            metas
        ):

            context += f"""
FILE:
{meta['file']}

{doc}

===================================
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

        print(
            "\n🤖 Assistant:\n"
        )

        print(
            response["message"]["content"]
        )

        print(
            "\n" + "=" * 80 + "\n"
        )

        continue

    # --------------------------------------------
    # GENERAL CHAT
    # --------------------------------------------

    response = ollama.chat(
        model="qwen3:8b",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    print(
        "\n🤖 Assistant:\n"
    )

    print(
        response["message"]["content"]
    )

    print(
        "\n" + "=" * 80 + "\n"
    )