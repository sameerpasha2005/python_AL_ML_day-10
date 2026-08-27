# Keyword Search vs Semantic Search

## Objective

The goal of this task is to understand the difference between **keyword search** and **semantic search** and compare their retrieval quality using 10 test questions.

---

## 1. What is Keyword Search?

Keyword search looks for the **exact words** or closely matching words in a document.

For example:

**Question:**

> How can I take vacation?

**Document:**

> Employees may request leave through the HR portal.

A keyword search may fail because:

```text
vacation ≠ leave
```

The words are different even though they have a similar meaning.

---

## 2. What is Semantic Search?

Semantic search looks at the **meaning of the question** instead of only matching exact words.

For example:

```text
vacation ≈ leave
```

Therefore, semantic search can understand that:

> "How can I take vacation?"

is related to:

> "Employees may request leave through the HR portal."

Semantic search normally uses **embeddings** to represent text as vectors and retrieve documents with similar meanings.

---

## 3. Example Comparison

| Question                           | Relevant Document                                                     | Keyword Search | Semantic Search |
| ---------------------------------- | --------------------------------------------------------------------- | -------------- | --------------- |
| How can I take vacation?           | Employees may request leave through the HR portal.                    | ❌ Poor         | ✅ Good          |
| How do I get paid?                 | Employees receive their salary on the last working day of each month. | ❌ Poor         | ✅ Good          |
| Can my manager approve my absence? | Managers are responsible for approving leave requests.                | ⚠️ May work    | ✅ Good          |
| How do I record my working hours?  | Employees must record attendance through the attendance system.       | ⚠️ May work    | ✅ Good          |
| Where can I see company rules?     | Company policies are available in the employee portal.                | ⚠️ May work    | ✅ Good          |

---

# 4. Test Questions

The following 10 questions should be used to compare keyword and semantic retrieval.

### Test Question 1

**Question:**

> How can I take vacation?

**Expected relevant document:**

> Employees may request leave through the HR portal.

**Keyword Search:** ❌ May fail because `vacation` and `leave` are different words.

**Semantic Search:** ✅ Should retrieve the leave policy.

---

### Test Question 2

**Question:**

> I need some days off. How do I apply?

**Expected relevant document:**

> Employees can apply for casual leave through the HR portal.

**Keyword Search:** ⚠️ May have difficulty because `days off` is different from `leave`.

**Semantic Search:** ✅ Should understand that `days off` refers to leave.

---

### Test Question 3

**Question:**

> When will I receive my monthly payment?

**Expected relevant document:**

> Employees receive their salary on the last working day of each month.

**Keyword Search:** ⚠️ May fail if the document uses `salary` while the question uses `payment`.

**Semantic Search:** ✅ Should identify the salary policy.

---

### Test Question 4

**Question:**

> Where can I find information about my pay?

**Expected relevant document:**

> Salary details are available through the employee payroll system.

**Keyword Search:** ⚠️ Possible weak match.

**Semantic Search:** ✅ Should understand `pay` and `salary` have related meanings.

---

### Test Question 5

**Question:**

> What should I do if I forget to mark my attendance?

**Expected relevant document:**

> Employees must record attendance through the attendance management system.

**Keyword Search:** ⚠️ May not strongly match `mark attendance` and `record attendance`.

**Semantic Search:** ✅ Should retrieve the attendance policy.

---

### Test Question 6

**Question:**

> Who decides whether my leave is accepted?

**Expected relevant document:**

> Managers are responsible for approving leave requests.

**Keyword Search:** ⚠️ May provide a weak match.

**Semantic Search:** ✅ Should retrieve the leave policy because `accepted` and `approved` have similar meanings.

---

### Test Question 7

**Question:**

> Where can I read the rules employees must follow?

**Expected relevant document:**

> Company policies are available in the employee portal.

**Keyword Search:** ⚠️ May struggle with `rules` versus `policies`.

**Semantic Search:** ✅ Should understand the relationship between rules and policies.

---

### Test Question 8

**Question:**

> Can I submit my time record online?

**Expected relevant document:**

> Employees must record attendance through the attendance management system.

**Keyword Search:** ⚠️ May have difficulty because `time record` is different from `attendance`.

**Semantic Search:** ✅ Should retrieve the attendance document.

---

### Test Question 9

**Question:**

> How early should I ask for time away from work?

**Expected relevant document:**

> Leave requests should be submitted before the planned leave date.

**Keyword Search:** ❌ May fail because `time away from work` does not contain the word `leave`.

**Semantic Search:** ✅ Should identify the leave policy.

---

### Test Question 10

**Question:**

> What website or system should I use to request time off?

**Expected relevant document:**

> Employees may request leave through the HR portal.

**Keyword Search:** ⚠️ May produce a weak result.

**Semantic Search:** ✅ Should retrieve the leave policy.

---

# 5. Retrieval Quality Comparison

Use the following simple scoring system:

```text
1 = Relevant document retrieved
0 = Relevant document not retrieved
```

Example:

| Test        | Keyword Search | Semantic Search |
| ----------- | -------------: | --------------: |
| Question 1  |              0 |               1 |
| Question 2  |              0 |               1 |
| Question 3  |              0 |               1 |
| Question 4  |              0 |               1 |
| Question 5  |              0 |               1 |
| Question 6  |              0 |               1 |
| Question 7  |              0 |               1 |
| Question 8  |              0 |               1 |
| Question 9  |              0 |               1 |
| Question 10 |              0 |               1 |

> The exact keyword-search results depend on the search implementation. The table above represents the expected outcome when the questions deliberately use synonyms or different wording.

---

# 6. Calculate Retrieval Accuracy

Use:

```text
Accuracy =
Relevant Results Retrieved / Total Questions × 100
```

For example, if keyword search retrieves 4 relevant documents out of 10:

```text
Keyword Search Accuracy

= 4 / 10 × 100
= 40%
```

If semantic search retrieves 9 relevant documents:

```text
Semantic Search Accuracy

= 9 / 10 × 100
= 90%
```

---

# 7. Final Comparison

### Keyword Search

Keyword search is useful when the user uses the same words that appear in the documents.

```text
Question
   ↓
Find matching keywords
   ↓
Retrieve documents
```

Its main limitation is that it may not understand synonyms or different ways of expressing the same idea.

---

### Semantic Search

Semantic search focuses on the meaning of the query.

```text
Question
   ↓
Generate embedding
   ↓
Compare vector similarity
   ↓
Retrieve semantically similar documents
```

It can understand relationships such as:

```text
vacation → leave
pay → salary
rules → policies
days off → leave
accepted → approved
time record → attendance
```

---

# 8. Conclusion

Keyword search mainly depends on **word matching**, while semantic search focuses on **meaning**.

For example:

```text
"How can I take vacation?"
```

and

```text
"Employees may request leave through the HR portal."
```

use different words, but they have a related meaning.

Therefore:

```text
Keyword Search
     ↓
Exact / similar words
     ↓
Can miss relevant documents


Semantic Search
     ↓
Meaning / semantic similarity
     ↓
Can retrieve relevant documents
even when different words are used
```

The 10-question experiment should demonstrate that **semantic search is generally better for natural-language questions where users may use different words from the documents**.
