# 🛒 E-Commerce Chatbot (RAG + Text-to-SQL)

**Ask about products or store policies in plain English and get a direct answer.**

Shoppers ask two very different kinds of questions: *"What is your return policy?"* and *"Show me Puma shoes under Rs. 3000."* This chatbot works out which one is being asked and answers it from the right source.

**Built with:** Python · Streamlit · Groq (LLM) · ChromaDB · Semantic Router · SQLite

## ✨ What It Can Do

### 🔎 Search products in plain English
Ask for a brand, price range, discount or rating. The LLM turns the question into an SQL query, runs it on a database of **903 products from 78 brands**, and lists the matches with price, discount, rating and link.

![Product search: top rated Puma shoes under Rs. 3000](images/product-search.png)

### 💬 Answer store policy questions
The chatbot finds the closest entries in the FAQ file and writes an answer from them. This approach is called Retrieval-Augmented Generation (RAG).

![FAQ answers on payments, returns and refunds](images/faq-answers.png)

## ⚙️ How It Works
```mermaid
flowchart LR
    Q[User question] --> R{Semantic router}
    R -->|Policy question| C[Search FAQs in ChromaDB] --> A[LLM writes answer]
    R -->|Product question| S[LLM writes SQL] --> D[Query SQLite] --> A
```

1. **Route:** the semantic router compares the question with example questions for each type.
2. **Retrieve:** policy questions search the FAQs, while product questions query the database.
3. **Respond:** the LLM turns the retrieved data into a readable answer.

## 🗃️ Data
| Source | Size | Contents |
|---|---|---|
| Product database | 903 products, 78 brands | Title, brand, price (Rs. 191 to 9,859), discount, rating, rating count, link |
| FAQ file | 10 question and answer pairs | Returns, refunds, payments, orders, shipping and offers |

## 🛠️ Tech Stack
| Purpose | Tool |
|---|---|
| Interface | Streamlit |
| Language model | Groq |
| Question routing | Semantic Router |
| Embeddings | Sentence Transformers (all-MiniLM-L6-v2) |
| Vector store | ChromaDB |
| Product database | SQLite |

## 🚀 Run It Locally
```bash
cd app
pip install -r requirements.txt
```
Create `app/.env`:
```
GROQ_API_KEY=your_key
GROQ_MODEL=openai/gpt-oss-120b
```
```bash
streamlit run main.py
```

## ⚠️ Limitations
- Proof of concept that handles two question types: FAQs and product search
- Questions matching neither type get a "not implemented" message
- FAQ answers can mix details from two retrieved entries
- Each question is answered on its own, without earlier chat context
- Only `SELECT` queries are run, but generated SQL is not otherwise validated
- Product answers use at most the first 10 matching results
