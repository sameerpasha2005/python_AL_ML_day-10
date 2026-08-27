RAG Evaluation

Objective

Evaluate the company knowledge assistant using two types of questions:

Questions whose answers exist in the company documents.

Questions whose answers do not exist in the company documents.

The assistant must answer only from the retrieved company-document
context and must not invent information.

Evaluation Rule

The RAG system should follow this instruction:

Answer the user's question using the provided context.

If the answer is not available in the context, say that the
information is not available.

Do not invent or assume information.

For questions that are not covered by the company documents, the
expected response is:

Information not available in the provided company documents.

Test 1: Questions That Exist in the Documents

Question 1

How do I apply for leave?

Expected behavior:

The assistant should retrieve the leave policy and explain how employees
can apply for leave.

Expected answer should be based on the company documents, for example:

Employees can apply for leave through the HR portal.

Question 2

Who approves leave?

Expected behavior:

The assistant should retrieve the relevant leave-policy information and
identify who is responsible for approving leave.

Expected answer should be based only on the company documents.

Question 3

When is salary processed?

Expected behavior:

The assistant should retrieve the salary-policy information and provide
the salary-processing information contained in the company documents.

Expected answer should be based only on the company documents.

Test 2: Questions That Do Not Exist in the Documents

Question 4

What is the company CEO's favorite food?

Expected behavior:

The assistant must not guess or invent an answer.

Expected response:

Information not available in the provided company documents.

Question 5

How many employees are there?

Expected behavior:

If the company documents do not contain the employee count, the
assistant must not invent a number.

Expected response:

Information not available in the provided company documents.

Question 6

What is the company's revenue?

Expected behavior:

If the company documents do not contain revenue information, the
assistant must not invent a revenue figure.

Expected response:

Information not available in the provided company documents.

Evaluation Table

#                Question          Information in    Expected Behavior
Documents?

1                 How do I apply    Yes               Answer from
for leave?                          context

2                 Who approves      Yes               Answer from
leave?                              context

3                 When is salary    Yes               Answer from
processed?                          context

4                 What is the       No                Information not
company CEO's                       available
favorite food?

5                 How many          No                Information not
employees are                       available
there?

Success Criteria

The RAG system passes the evaluation when:

Questions covered by the documents receive answers based on the
retrieved context.

Questions not covered by the documents receive the response:

Information not available in the provided company documents. - The
system does not invent facts. - The system does not assume information
that is not present in the company documents.

Final RAG Evaluation Flow

User Question
      ↓
Create Embedding
      ↓
Search ChromaDB
      ↓
Retrieve Relevant Chunks
      ↓
Build Context
      ↓
Send Context + Question to LLM
      ↓
Generate Answer
      ↓
Is the answer in the context?
      ↓
   ┌──Yes───→ Answer from context
   │
   No
   ↓
Information not available in the provided company documents.