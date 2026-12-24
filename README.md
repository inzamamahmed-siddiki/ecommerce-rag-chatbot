# 🛒 E-Commerce Chatbot (RAG + Text-to-SQL)

A chatbot for an e-commerce platform that answers policy questions and searches products in plain English. A semantic router sends each question to the right pipeline: FAQ retrieval or database search.

## 📸 Demo
**Product search**

![Product search: top rated Puma shoes under Rs. 3000](images/product-search.png)

**FAQ answers**

![FAQ answers on payments, returns and refunds](images/faq-answers.png)

## ✨ What It Does
| You ask | How it answers |
|---|---|
| "How can I track my order?" | Retrieves matching FAQs and generates an answer (RAG) |
| "Puma shoes under Rs. 3000" | Converts the question to SQL and queries the product database |

## ⚙️ How It Works
```mermaid
flowchart LR
    Q[User question] --> R{Semantic router}
    R -->|FAQ| C[ChromaDB search] --> L[LLM answer]
    R -->|Product| S[LLM writes SQL] --> D[SQLite] --> L
```

## 🗃️ Data
| Source | Size | Contents |
|---|---|---|
| Product database | 903 products, 78 brands | Title, brand, price (Rs. 191 to 9,859), discount, rating, rating count, link |
| FAQ file | 10 questions | Question and answer pairs |

## 🛠️ Tech Stack
Python · Streamlit · Groq (LLM) · ChromaDB · Sentence Transformers (all-MiniLM-L6-v2) · Semantic Router · SQLite

## 🚀 Run It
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
- Proof of concept with two intents (FAQ and product search)
- Questions that match neither intent get a "not implemented" message
- FAQ answers can combine details from two retrieved entries, so check them against the FAQ file
- Each question is answered on its own, without earlier chat context
- Only `SELECT` queries are run, but generated SQL is not otherwise validated
- Product answers use at most the first 10 matching results
