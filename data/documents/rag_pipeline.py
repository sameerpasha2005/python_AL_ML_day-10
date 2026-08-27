import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_collection(
    name="documents"
)

question = input("Ask a question: ")

question_embedding = model.encode(question).tolist()

results = collection.query(
    query_embeddings=[question_embedding],
    n_results=3
)

documents = results["documents"][0]

print("\nRetrieved Documents:")
print("--------------------")

for i, document in enumerate(documents, start=1):
    print(f"\nChunk {i}:")
    print(document)

context = "\n\n".join(documents)

print("\n\nContext sent to LLM:")
print("--------------------")
print(context)

prompt = f"""
Answer the user's question using only the information
provided in the context.

Context:
{context}

Question:
{question}

Answer:
"""

print("\n\nRAG Prompt:")
print("-----------")
print(prompt)