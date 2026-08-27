from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")


sentence_a1 = "I need a taxi."
sentence_b1 = "I want to book a cab."

vector_a1 = model.encode([sentence_a1])
vector_b1 = model.encode([sentence_b1])

score_1 = cosine_similarity(vector_a1, vector_b1)[0][0]

sentence_a2 = "I need a taxi."
sentence_b2 = "Python is a programming language."

vector_a2 = model.encode([sentence_a2])
vector_b2 = model.encode([sentence_b2])

score_2 = cosine_similarity(vector_a2, vector_b2)[0][0]

print("=" * 60)

print("PAIR 1 - RELATED")
print("Sentence A:")
print(sentence_a1)

print("\nSentence B:")
print(sentence_b1)

print("\nSimilarity Score:")
print(round(score_1, 4))


print("\n" + "=" * 60)

print("PAIR 2 - UNRELATED")
print("Sentence A:")
print(sentence_a2)

print("\nSentence B:")
print(sentence_b2)

print("\nSimilarity Score:")
print(round(score_2, 4))

print("\n" + "=" * 60)

if score_1 > score_2:
    print("The taxi/cab sentences are more semantically similar.")
else:
    print("The Python sentence is more similar.")