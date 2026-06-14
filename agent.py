from langchain_ollama import ChatOllama
from tools import TOOL_MAP
import time



def log(stage, message):

    print(
        f"[{time.strftime('%H:%M:%S')}] "
        f"[{stage}] {message}"
    )


class APISelectorAgent:

    def __init__(self, vectorstore):

        log("INIT", "Loading vectorstore + LLM")

        self.retriever = vectorstore.as_retriever(
            search_kwargs={"k": 3}
        )

        self.llm = ChatOllama(
            model="gemma2:2b",
            temperature=0
        )

        log("INIT", "Agent ready")

    def choose_api(self, question):

        log("STEP 1", "Retrieving relevant APIs from Chroma")

        docs = self.retriever.invoke(question)

        if not docs:

            log("STEP 1", "No documents found")

            return None

        options = [
            {
                "api": d.metadata["api_name"],
                "desc": d.page_content
            }
            for d in docs
        ]

        log(
            "STEP 1",
            f"Retrieved APIs: {[o['api'] for o in options]}"
        )

        log("STEP 2", "Building LLM prompt")

        prompt = f"""
You are an AI telecom support agent.

USER REQUEST:
{question}

AVAILABLE APIS:
"""

        for o in options:

            prompt += f"""
API: {o['api']}
Description: {o['desc']}
"""

        prompt += """

Return ONLY the API name or NONE.
"""

        log("STEP 3", "Sending request to LLM (Ollama)")

        result = self.llm.invoke(prompt)

        api_name = result.content.strip()

        log("STEP 3", f"LLM selected: {api_name}")

        if api_name == "NONE":
            return None

        return api_name

    def run(self, question, phone="09123456789"):

        log("REQUEST", f"User input: {question}")

        api_name = self.choose_api(question)

        if api_name is None:

            log("FINAL", "No matching API found")

            return {
                "selected_api": "NONE",
                "result": (
                    "I couldn't find a matching functionality "
                    "in the system."
                )
            }

        log("STEP 4", f"Executing tool: {api_name}")

        if api_name not in TOOL_MAP:

            log("ERROR", "Invalid API returned by LLM")

            return {
                "selected_api": "UNKNOWN",
                "result": "System error: invalid API selected."
            }

        result = TOOL_MAP[api_name](phone)

        log("STEP 5", f"Tool result: {result}")

        return {
            "selected_api": api_name,
            "result": result
        }