from sentence_transformers import SentenceTransformer
import chromadb


embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_collection(
    name="company_documents"
)

evaluation_questions = [
    {
        "question": "How do I apply for leave?",
        "expected_source": "leave_policy.txt"
    },
    {
        "question": "Who approves leave?",
        "expected_source": "leave_policy.txt"
    },
    {
        "question": "When should I submit a leave request?",
        "expected_source": "leave_policy.txt"
    },
    {
        "question": "When is salary processed?",
        "expected_source": "salary_policy.txt"
    },
    {
        "question": "What should I do if there is a salary issue?",
        "expected_source": "salary_policy.txt"
    },
    {
        "question": "What is the attendance rule?",
        "expected_source": "attendance_policy.txt"
    },
    {
        "question": "What happens if an employee is late?",
        "expected_source": "attendance_policy.txt"
    },
    {
        "question": "What are the general HR policies?",
        "expected_source": "hr_policy.txt"
    },
    {
        "question": "What rules should employees follow?",
        "expected_source": "company_policy.txt"
    },
    {
        "question": "What should employees do regarding company property?",
        "expected_source": "company_policy.txt"
    }
]


def retrieve_source(question, top_k=1):

    # Create embedding for question
    query_embedding = embedding_model.encode(
        question
    ).tolist()

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    # Check whether anything was retrieved
    if not results["metadatas"]:
        return "No result"

    if not results["metadatas"][0]:
        return "No result"

    # Get source from metadata
    metadata = results["metadatas"][0][0]

    return metadata.get("source", "Unknown")

correct = 0
total = len(evaluation_questions)

print("=" * 80)
print("RETRIEVAL EVALUATION")
print("=" * 80)

for item in evaluation_questions:

    question = item["question"]
    expected_source = item["expected_source"]

    # Retrieve source
    retrieved_source = retrieve_source(question)

    # Compare expected and retrieved source
    if retrieved_source == expected_source:
        result = "Correct"
        correct += 1
    else:
        result = "Incorrect"

    print()
    print("Question:")
    print(question)

    print("Expected Source:")
    print(expected_source)

    print("Retrieved Source:")
    print(retrieved_source)

    print("Result:")
    print(result)

    print("-" * 80)


accuracy = (correct / total) * 100

print()
print("=" * 80)
print("EVALUATION SUMMARY")
print("=" * 80)

print(f"Correct: {correct} / {total}")
print(f"Retrieval Accuracy = {accuracy:.2f}%")