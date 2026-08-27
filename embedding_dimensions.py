from sentence_transformers import SentenceTransformer


sentences = [
    "I want to book a cab",
    "I need a taxi",
    "Python is a programming language",
    "The weather is very cold today"
]


model = SentenceTransformer("all-MiniLM-L6-v2")


embeddings = model.encode(sentences)


for sentence, embedding in zip(sentences, embeddings):

    print("=" * 70)

    print("Text:")
    print(sentence)

    print("\nEmbedding:")
    print(embedding)

    print("\nNumber of Dimensions:")
    print(len(embedding))


print("\n" + "=" * 70)

print("Example Embedding")

print("Text:")
print(sentences[0])

print("\nFirst 10 numerical values:")

print(embeddings[0][:10])

print("\nTotal Dimensions:")
print(len(embeddings[0]))


print("\n" + "=" * 70)

print("Embedding Dimensions")

dimensions = [3, 10, 100, 384, 768, 1536]

for dimension in dimensions:
    print(f"{dimension} dimensions = {dimension} numerical values")



print("\n" + "=" * 70)

print("Important Concept:")

print("An em    bedding is NOT simply a list of random numbers.")

print(
    "The embedding model generates    values   p "
    "that represent information about the meaning of the text."
)

print(
    "Semantically related sentences tend to have "
    "similar representations in the embedding space."
)