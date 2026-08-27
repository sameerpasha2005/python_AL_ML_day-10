import chromadb
from sentence_transformers import SentenceTransformer


embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_collection(
    name="company_documents"
)


def search_documents(question, top_k=3):

    question_embedding = embedding_model.encode(
        question
    ).tolist()

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k
    )

    documents = results["documents"][0]

    return documents


def build_context(documents):

    context = "\n\n".join(documents)

    return context


def create_prompt(question, context):

    prompt = f"""
Answer the user's question using the provided context.

If the answer is not available in the context,
say that the information is not available.

Do not invent or assume information.

Context:
{context}

User Question:
{question}

Answer:
"""

    return prompt


def rag_pipeline(question):

    print("\n[1] Searching documents...")

    documents = search_documents(question)

    print("[2] Documents retrieved:", len(documents))

    print("\n[3] Retrieved Documents:")

    for i, document in enumerate(documents, start=1):
        print(f"\n--- Document {i} ---")
        print(document)

    print("\n[4] Building context...")

    context = build_context(documents)

    print("\n[5] Creating prompt...")

    prompt = create_prompt(question, context)

    return prompt


if __name__ == "__main__":

    question = "How do I apply for leave?"

    prompt = rag_pipeline(question)

    print("\n==============================")
    print("USER QUESTION")
    print("==============================")

    print(question)

    print("\n==============================")
    print("GENERATED PROMPT")
    print("==============================")

    print(prompt)