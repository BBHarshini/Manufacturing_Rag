import os
import streamlit as st
import time

from ingestion import extract_documents
from chunking import split_documents

from vector_store import create_vector_store
from retrieval import retrieve_documents

from generation import generate_answer


st.title("Manufacturing Knowledge Assistant")

uploaded_files = st.file_uploader(
    "Upload operational documents",
    type=["pdf", "xlsx", "xls", "docx", "png", "jpg"],
    accept_multiple_files=True
)


if st.button("Process Documents"):

    all_chunks = []

    for file in uploaded_files:

        path = os.path.join("documents", file.name)

        os.makedirs("documents", exist_ok=True)

        with open(path, "wb") as f:
            f.write(file.getbuffer())

        text = extract_documents(path)

# Convert list of extracted text into a single string
        if isinstance(text, list):
            text = "\n\n".join(str(item) for item in text)

        chunks = split_documents(text)

        from langchain_core.documents import Document

        for chunk in chunks:

            all_chunks.append(
                Document(
                    page_content=chunk,
                    metadata={"source": file.name}
                )
            )

    if all_chunks:

        create_vector_store(all_chunks)

        st.success(
            f"Successfully indexed {len(all_chunks)} chunks!"
        )


st.divider()

st.subheader("Ask your documents")

question = st.text_input("Enter your question")

if st.button("Generate Answer"):

    if question:

        with st.spinner("Searching documents..."):

            start = time.time()

            results = retrieve_documents(question)

            retrieval_time = time.time() - start

            print(f"Retrieval time: {retrieval_time:.2f} seconds")


            # Measure generation time
            start = time.time()

            answer = generate_answer(
                question,
                results
            )

            generation_time = time.time() - start

            print(f"Generation time: {generation_time:.2f} seconds")

            st.markdown("### Answer")

            st.write(answer)

            with st.expander("Retrieved evidence"):

                for doc, score in results:

                    st.write(doc.metadata)

                    st.write(doc.page_content)

                    st.write(f"Distance: {score}")