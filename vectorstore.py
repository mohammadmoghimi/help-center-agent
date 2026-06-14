from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from db import load_apis


def build_vectorstore():

    rows = load_apis()

    docs = []

    for api_name, desc in rows:

        docs.append(
            Document(
                page_content=desc,
                metadata={
                    "api_name": api_name
                }
            )
        )

    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    vectorstore = Chroma.from_documents(
        docs,
        embeddings
    )

    return vectorstore