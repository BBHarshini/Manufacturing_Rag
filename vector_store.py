from langchain_chroma import Chroma

from embeddings import get_embeddings

from config import CHROMA_FOLDER


def create_vector_store(documents):

    embeddings = get_embeddings()

    db = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=CHROMA_FOLDER
    )

    return db


def load_vector_store():

    embeddings = get_embeddings()

    db = Chroma(
        persist_directory=CHROMA_FOLDER,
        embedding_function=embeddings
    )

    return db