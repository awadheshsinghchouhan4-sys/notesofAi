import streamlit as st
import ollama

# Load documents
with open("documents.txt", "r") as file:
    documents = file.readlines()

st.title("Local Search Application with Ollama")

query = st.text_input("Enter your search query")

if st.button("Search"):

    # Simple keyword search
    results = []

    for doc in documents:
        if query.lower() in doc.lower():
            results.append(doc)

    if results:

        context = "\n".join(results)

        prompt = f"""
        Answer the user's question based on the following information.

        Information:
        {context}

        Question:
        {query}
        """

        response = ollama.chat(
            model="llama3",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        st.subheader("Answer")
        st.write(response["message"]["content"])

    else:
        st.warning("No matching documents found.")