from sentence_transformers import SentenceTransformer

import chromadb
model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_collection(name="company_documents")

def semantic_search(question, top_k=3):

    # Convert question into embedding
    question_embedding = model.encode(question).tolist()

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k
    )

    documents = results["documents"][0]
    distances = results["distances"][0]
    metadatas = results["metadatas"][0]

    print("\n" + "=" * 60)
    print("Question:", question)
    print("=" * 60)

    # Display results
    for i, (document, distance, metadata) in enumerate(
        zip(documents, distances, metadatas),
        start=1
    ):

        # ChromaDB cosine distance:
        # similarity = 1 - distance
        similarity = 1 - distance

        print(f"\nResult {i}")
        print("-" * 60)

        print("Source:", metadata.get("source", "Unknown"))
        print("Chunk:", metadata.get("chunk", "Unknown"))
        print(f"Similarity: {similarity:.4f}")
        print(f"Distance: {distance:.4f}")

        print("Content:")
        print(document)



test_questions = [
    "How can I apply for leave?",
    "When will I receive my salary?",
    "What happens if I come late?",
    "Who approves leave?",
    "What is the attendance policy?",
    "How do I request vacation?"
]


for question in test_questions:
    semantic_search(question, top_k=3)