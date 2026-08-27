from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = [
    "I want to book a cab",
    "I need a taxi",
    "How can I reserve a ride?",
    "I want to order food",
    "How can I buy a pizza?",
    "What is the weather today?",
    "Tell me today's temperature"
]

embeddings = model.encode(documents)

print("Number of documents:", len(documents))
print("Embedding shape:", embeddings.shape)


print("\nFirst document:")
print(documents[0])

print("\nEmbedding:")
print(embeddings[0])

vector = embeddings[0]

print("\nVector:")
print(vector)

print("\nVector Dimension:")
print(len(vector))

query = "I need to get a taxi"

query_embedding = model.encode([query])

similarities = cosine_similarity(
    query_embedding,
    embeddings
)[0]


print("\nQuery:")
print(query)

print("\nSimilarity Scores:")

for document, score in zip(documents, similarities):
    print(f"{score:.4f} -> {document}")

best_index = np.argmax(similarities)

best_document = documents[best_index]
best_score = similarities[best_index]


print("\nMost Similar Document:")
print(best_document)

print("\nSimilarity Score:")
print(round(best_score, 4))


top_indices = np.argsort(similarities)[::-1]

print("\nTop 3 Similar Documents:")

for index in top_indices[:3]:
    print(
        f"{similarities[index]:.4f} -> {documents[index]}"
    )