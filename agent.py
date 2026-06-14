from langchain_ollama import (
    ChatOllama
)

from config import *

from tools import *

tool_map = {

    "recover_pin":
        recover_pin,

    "check_balance":
        check_balance,

    "activate_roaming":
        activate_roaming,

    "block_sim":
        block_sim,

    "change_plan":
        change_plan
}


class SupportAgent:

    def __init__(self, vectorstore):

        self.vectorstore = vectorstore

        self.retriever = (
            vectorstore.as_retriever(
                search_kwargs={"k": 1}
            )
        )

        self.llm = ChatOllama(
            model=OLLAMA_MODEL,
            temperature=0
        )

    def run(
        self,
        question,
        phone="09123456789"
    ):

        docs = self.retriever.invoke(
            question
        )

        api_name = docs[0].metadata[
            "api_name"
        ]

        result = tool_map[
            api_name
        ](phone)

        return {

            "selected_api":
                api_name,

            "result":
                result
        }