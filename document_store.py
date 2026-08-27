import os
import chromadb
from sentence_transformers import SentenceTransformer

DOCUMENTS_FOLDER = "data/documents"
CHROMA_FOLDER = "chroma_db"

# Embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


client = chromadb.PersistentClient(path=CHROMA_FOLDER)

collection = client.get_or_create_collection(
    name="company_documents"
)


def split_into_chunks(text, chunk_size=500, overlap=50):
    """
    Split text into overlapping chunks.
    """

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(words[start:end])

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def load_documents():

    documents = []

    for filename in os.listdir(DOCUMENTS_FOLDER):

        file_path = os.path.join(
            DOCUMENTS_FOLDER,
            filename
        )

        if not filename.endswith(".txt"):
            continue

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            text = file.read()

        documents.append(
            {
                "filename": filename,
                "text": text
            }
        )

    return documents


def store_documents():

    documents = load_documents()

    total_chunks = 0

    for document in documents:

        filename = document["filename"]
        text = document["text"]

        print(f"\nProcessing: {filename}")

        # Step 1: Split into chunks
        chunks = split_into_chunks(text)

        print(f"Chunks created: {len(chunks)}")

        # Step 2: Generate embeddings
        embeddings = model.encode(chunks).tolist()

        ids = []
        metadatas = []

        for index, chunk in enumerate(chunks):

            chunk_id = f"{filename}_chunk_{index + 1}"

            ids.append(chunk_id)

            metadatas.append(
                {
                    "source": filename,
                    "chunk": index + 1
                }
            )

        # Step 3: Store in ChromaDB
        collection.add(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas
        )

        total_chunks += len(chunks)

    print("\n--------------------------------")
    print("Documents stored:", len(documents))
    print("Chunks stored:", total_chunks)
    print("--------------------------------")

def verify_database():

    print("\n========== DATABASE VERIFICATION ==========")

    # Number of chunks
    total_chunks = collection.count()

    print("\nTotal chunks stored:", total_chunks)

    if total_chunks == 0:
        print("Database is empty.")
        return

    # Get stored records
    results = collection.get(
        include=[
            "documents",
            "metadatas"
        ]
    )

    print("\nStored Chunks:\n")

    for i in range(len(results["ids"])):

        print("ID:", results["ids"][i])

        print(
            "Document:",
            results["documents"][i]
        )

        print(
            "Metadata:",
            results["metadatas"][i]
        )

        print("--------------------------------")


if __name__ == "__main__":

    store_documents()

    verify_database()