from db import get_all_functionalities

from langchain_core.documents import Document

from langchain_ollama import (
    OllamaEmbeddings
)

from langchain_community.vectorstores import (
    Chroma
)

from config import *


def build_vectorstore():

    rows = get_all_functionalities()

    documents = []

    for api_name, description in rows:

        documents.append(

            Document(

                page_content=description,

                metadata={
                    "api_name": api_name
                }
            )
        )

    embeddings = OllamaEmbeddings(
        model=EMBED_MODEL
    )

    vectorstore = Chroma.from_documents(
        documents,
        embeddings
    )

    return vectorstore