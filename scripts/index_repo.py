import os
import chromadb
from sentence_transformers import SentenceTransformer

REPO_PATH = "./simple-springboot-app"

client = chromadb.PersistentClient(path="./chroma_db")

try:
    client.delete_collection("repository")
except:
    pass

collection = client.create_collection("repository")

model = SentenceTransformer("all-MiniLM-L6-v2")


def chunk_text(text, chunk_size=1000, overlap=200):

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunks.append(text[start:end])

        start += chunk_size - overlap

    return chunks


counter = 0

for root, dirs, files in os.walk(REPO_PATH):

    for file in files:

        if not file.endswith(
            (
                ".java",
                ".xml",
                ".md",
                ".properties",
                ".yml",
                ".yaml",
                ".txt",
            )
        ):
            continue

        path = os.path.join(root, file)

        try:

            with open(
                path,
                "r",
                encoding="utf-8",
                errors="ignore"
            ) as f:

                content = f.read()

            chunks = chunk_text(content)

            for chunk_index, chunk in enumerate(chunks):

                embedding = model.encode(chunk).tolist()

                collection.add(
                    ids=[
                        f"{counter}_{chunk_index}"
                    ],
                    documents=[chunk],
                    embeddings=[embedding],
                    metadatas=[
                        {
                            "file": path,
                            "filename": file,
                            "chunk": chunk_index
                        }
                    ]
                )

            print(
                f"Indexed: {file} "
                f"({len(chunks)} chunks)"
            )

            counter += 1

        except Exception as e:

            print(f"Failed: {path}")
            print(e)

print("\nIndexing Complete")