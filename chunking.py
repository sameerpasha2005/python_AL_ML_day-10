# chunking.py


def split_with_overlap(text, chunk_size, overlap):
    """
    Split text into chunks with overlapping words.

    Parameters:
        text (str): Input document
        chunk_size (int): Number of words in each chunk
        overlap (int): Number of words shared between chunks

    Returns:
        list: List of overlapping chunks
    """

    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(words[start:end])

        chunks.append(chunk)

        # Move forward while keeping the overlap
        start += chunk_size - overlap

    return chunks


document = """
Machine learning is a branch of artificial intelligence that allows
computers to learn patterns from data and make predictions. Instead of
programming every rule manually, machine learning algorithms learn from
examples and historical data.

Supervised learning uses labeled data to train a model. Regression is used
to predict continuous values such as house prices. Classification is used
to predict categories such as spam or not spam.

Unsupervised learning works with data that does not contain predefined
labels. Clustering is an example of unsupervised learning. It groups
similar data points based on their characteristics.

Natural language processing allows computers to process and understand
human language. Text can be converted into numerical representations using
embeddings. Embeddings represent words, sentences, or documents as vectors.

Large documents are often divided into smaller pieces called chunks.
Chunking makes it easier to process documents and create embeddings.
The embeddings can then be stored in a vector database.

Retrieval augmented generation combines document retrieval with language
models. When a user asks a question, relevant chunks can be retrieved from
the vector database and provided to the language model as context.

Choosing the correct chunk size is important. Extremely large chunks may
contain too much unrelated information. Extremely small chunks may lose
important context.

Chunk overlap allows some words from one chunk to appear in the next chunk.
This helps preserve information when an important sentence or concept is
located near a chunk boundary.
"""


chunk_size = 200
overlap = 50

chunks = split_with_overlap(
    document,
    chunk_size,
    overlap
)


print("=" * 60)
print("CHUNKING WITH OVERLAP")
print("=" * 60)

print("\nOriginal Characters:", len(document))
print("Original Words:", len(document.split()))
print("Chunk Size:", chunk_size)
print("Overlap:", overlap)
print("Number of Chunks:", len(chunks))


for index, chunk in enumerate(chunks, start=1):

    print("\n" + "=" * 60)
    print(f"CHUNK {index}")
    print("=" * 60)

    print(chunk)

    print("\nNumber of Words:", len(chunk.split()))