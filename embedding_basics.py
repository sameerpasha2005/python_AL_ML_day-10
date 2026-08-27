# embedding_demo.py

from sentence_transformers import SentenceTransformer


# Step 1: Create sentences
sentences = [
    "I want to book a cab",
    "I need a taxi",
    "Python is a programming language",
    "The weather is very cold today"
]


# Step 2: Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Step 3: Convert sentences into embeddings
embeddings = model.encode(sentences)


# Step 4: Print original text, embedding, and embedding length
for sentence, embedding in zip(sentences, embeddings):

    print("=" * 60)

    print("Original Text:")
    print(sentence)

    print("\nEmbedding:")
    print(embedding)

    print("\nEmbedding Length:")
    print(len(embedding))


print("=" * 60)