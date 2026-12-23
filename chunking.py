from langchain_text_splitters import RecursiveCharacterTextSplitter


from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(text):

    if not isinstance(text, str):
        raise TypeError(
            f"Expected string, received {type(text).__name__}"
        )

    if not text.strip():
        return []

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_text(text)

    return chunks