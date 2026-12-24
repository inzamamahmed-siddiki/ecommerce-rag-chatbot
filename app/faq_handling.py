import os
import chromadb
import pandas as pd

from groq import Groq
from pathlib import Path
from dotenv import load_dotenv
from chromadb.utils import embedding_functions

load_dotenv()

# initialize paths and clients
faqs_path = Path(__file__).parent / "Resources/faq_data.csv"

chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection_name_faq = 'faqs'
groq_client = Groq()

# embedding model
ef = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name = 'sentence-transformers/all-MiniLM-L6-v2' 
)

# ingest faq data into vector db
def ingest_faq_data(path):
    
    # check if collection already exists
    if collection_name_faq not in [c.name for c in chroma_client.list_collections()]:

        print("Ingesting FAQ data into Chromadb...")

        #create collection
        collection = chroma_client.get_or_create_collection(     
            name = collection_name_faq,
            embedding_function = ef
        )

        df = pd.read_csv(path)

        # prepare documents, metadata, and ids
        docs = df['question'].to_list()
        metadata = [{'answer': ans} for ans in df['answer'].to_list()]
        ids = [f"id_{i}" for i in range(len(docs))]

        # store data in chromadb
        collection.add(
            documents = docs,
            metadatas = metadata,
            ids = ids
        )

        print(f"FAQ Data successfully ingested into Chroma collection: {collection_name_faq}")

    else:
        print(f"Collection {collection_name_faq} already exists!")

# retrieve relevant faq entries
def get_relevant_qa(query):
    collection = chroma_client.get_collection(name = collection_name_faq)
    result = collection.query(
        query_texts = [query],
        n_results = 2
    )
    return result

# retrieval + generation pipeline
def faq_chain(query):
    result = get_relevant_qa(query)
    context = ''.join([r.get('answer') for r in result['metadatas'][0]])
    answer = generate_answer(query, context)

    return answer

# generate answer using llm
def generate_answer(query, context):
    
    # build prompt with query and context
    prompt = f'''
    Given the question and context below, generate the answer based on the context only.
    If you don't find the answer inside the context then say "I don't know".
    Do not make things up.

    QUESTION: {query}

    CONTEXT: {context}
    '''

    # call groq api
    chat_completion = groq_client.chat.completions.create(
        messages = [
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model = os.environ['GROQ_MODEL'],
    )

    # return generated response
    return chat_completion.choices[0].message.content

# run the chatbot
if __name__ == '__main__':
    ingest_faq_data(faqs_path)

    query = 'Do you take cash as payment?'
    answer = faq_chain(query)
    print(answer)