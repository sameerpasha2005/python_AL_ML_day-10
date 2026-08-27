# Vector Database

## 1. What is a Traditional Database?

A traditional database stores structured data using **rows and columns**.

Examples:

```text
MySQL
PostgreSQL
```

A table might look like:

| Employee_ID | Name  | Department | Salary |
| ----------- | ----- | ---------- | -----: |
| 101         | Ravi  | HR         |  30000 |
| 102         | Anil  | IT         |  45000 |
| 103         | Priya | Finance    |  40000 |

Traditional databases are very good for structured information and exact queries.

For example:

```sql
SELECT *
FROM employees
WHERE Department = 'IT';
```

This asks the database to find records where the `Department` value is exactly `IT`.

---

## 2. What is a Vector Database?

A vector database is designed to store and search **embeddings**.

An embedding converts text into a numerical vector.

Conceptually:

```text
Document
   ↓
Embedding Model
   ↓
Vector
   ↓
Vector Database
```

A vector database commonly stores information such as:

```text
Document
Embedding
Metadata
ID
```

Example:

```text
Document:
"Employees can apply for casual leave through the HR portal."

Embedding:
[0.21, -0.45, 0.78, 0.12, ...]

Metadata:
{
    "department": "HR",
    "document": "leave_policy.txt"
}

ID:
101
```

The actual vector can contain hundreds or thousands of numerical values depending on the embedding model.

---

## 3. Traditional Database vs Vector Database

### Traditional Database

```text
Structured Data
      ↓
Rows + Columns
      ↓
SQL Query
      ↓
Exact / Structured Results
```

Example:

```sql
SELECT *
FROM employees
WHERE Department = 'HR';
```

The database looks for records matching the specified condition.

---

### Vector Database

```text
Text
 ↓
Embedding
 ↓
Vector
 ↓
Similarity Search
 ↓
Semantically Similar Documents
```

For example, suppose the database contains:

```text
Document 1:
"Employees can apply for casual leave through the HR portal."

Document 2:
"Employees must submit leave requests before the planned leave date."

Document 3:
"Employees receive their salary on the last working day of each month."
```

A user asks:

```text
"How can I take a day off?"
```

A vector search converts the question into an embedding and compares it with the stored document embeddings.

It can identify the leave-related documents even though the exact words may be different.

---

# 4. SQL Text Search vs Semantic Search

This is an important difference.

## SQL LIKE Search

Suppose we use:

```sql
WHERE text LIKE '%leave%'
```

The database searches for the word or text pattern:

```text
leave
```

It can find:

```text
"Employees can apply for leave through the HR portal."
```

But it may not find a document containing:

```text
"Employees can request time off through the HR portal."
```

The second sentence has a similar meaning, but it does not contain the exact word `leave`.

---

## Semantic Vector Search

Semantic search focuses on **meaning**, not just exact words.

For example:

```text
User Question:
"How can I take a day off?"
```

The system converts the question into an embedding:

```text
Question
   ↓
Embedding
   ↓
[0.21, -0.14, 0.76, ...]
```

The stored documents also have embeddings:

```text
Document 1 → [0.20, -0.12, 0.74, ...]
Document 2 → [0.18, -0.10, 0.71, ...]
Document 3 → [-0.55, 0.80, -0.21, ...]
```

The vector database compares the vectors and finds the documents that are **most semantically similar**.

Therefore:

```text
"take a day off"
        ≈
"apply for leave"
```

because their meanings are related.

---

# 5. Simple Comparison

| Feature              | Traditional Database  | Vector Database                |
| -------------------- | --------------------- | ------------------------------ |
| Main purpose         | Structured data       | Semantic search                |
| Data                 | Rows and columns      | Vectors + documents + metadata |
| Query                | SQL                   | Similarity search              |
| Search type          | Exact / structured    | Meaning-based                  |
| Example              | `Department = 'HR'`   | "How can I take leave?"        |
| Understands meaning? | Usually no            | Yes, through embeddings        |
| Common use           | Business applications | AI / RAG / semantic search     |

---

# 6. Example

Suppose we have this document:

```text
Employees can apply for casual leave through the HR portal.
```

A traditional search might use:

```sql
WHERE text LIKE '%leave%'
```

It searches for the word:

```text
leave
```

A semantic search could receive:

```text
"I want to take a day off. How do I apply?"
```

Even though the query does not contain exactly the same sentence, the embedding captures the meaning.

Conceptually:

```text
User Query
"I want to take a day off"
          ↓
      Embedding
          ↓
   Vector Similarity
          ↓
Leave Policy Document
```

---

# 7. Why Do We Need Vector Databases?

Vector databases are especially useful when working with large amounts of unstructured text.

For example:

```text
Company Documents
      ↓
PDFs
HR Policies
Technical Documents
FAQs
Reports
      ↓
Embedding Model
      ↓
Vectors
      ↓
Vector Database
```

When a user asks a question, the system can search for the most relevant documents based on meaning.

This is commonly used in:

```text
RAG
Chatbots
Document Search
Question Answering
Recommendation Systems
Semantic Search
```

---

# 8. Key Concept to Remember

The most important difference is:

```text
Traditional Database

"What records exactly match my condition?"
              ↓
        SQL / Exact Search
```

Whereas:

```text
Vector Database

"What documents have a meaning similar to my question?"
              ↓
        Embeddings
              ↓
     Similarity Search
```

Remember:

```text
SQL LIKE Search
      ↓
Looks for matching text

Vector Search
      ↓
Looks for similar meaning
```

This is why vector databases are important in **AI and RAG applications**.
