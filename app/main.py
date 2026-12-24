import streamlit as st
from pathlib import Path
from router import router
from sql import sql_chain
from faq_handling import ingest_faq_data, faq_chain

faqs_path = Path(__file__).parent / "Resources/faq_data.csv"
ingest_faq_data(faqs_path)     # load faq data into vector db

# query routing block
def ask(query):
    route = router(query).name

    # route handling
    if route == 'faq':
        return faq_chain(query)
    
    elif route == 'sql':
        return sql_chain(query)

    else:
        return f"Route {route} not implemented yet"

st.title("E-Commerce Chatbot")

query = st.chat_input("Write Your Query")

# initialize chat history
if "messages" not in st.session_state: 
    st.session_state["messages"] = []

# display old messages
for message in st.session_state.messages:
    with st.chat_message(message['role']):
        st.markdown(message['content'])

# process new query
if query:
    with st.chat_message("user"):
        st.markdown(query)
    
    st.session_state.messages.append({"role": "user", "content": query})

    response = ask(query)
    with st.chat_message("assistant"):
        st.markdown(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})