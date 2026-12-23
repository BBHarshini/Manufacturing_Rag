from vector_store import load_vector_store


def retrieve_documents(question, k=5):

    db = load_vector_store()

    results = db.similarity_search_with_score(
        question,
        k=k
    )

    return results