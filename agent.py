from langchain_ollama import ChatOllama
from tools import TOOL_MAP


class APISelectorAgent:

    def __init__(self, vectorstore):

        self.retriever = vectorstore.as_retriever(
            search_kwargs={"k": 3}
        )

        self.llm = ChatOllama(
            model="gemma2:2b",
            temperature=0
        )

    def choose_api(self, question):

        docs = self.retriever.invoke(question)

        # ❗ Fallback if nothing retrieved
        if not docs:
            return None

        options = [
            {
                "api": d.metadata["api_name"],
                "desc": d.page_content
            }
            for d in docs
        ]

        prompt = f"""
You are an AI telecom support agent.

Your job is to select the BEST API to solve the user request.

---

USER REQUEST:
{question}

---

AVAILABLE APIS:
"""

        for i, o in enumerate(options, 1):

            prompt += f"""
{i}. API: {o['api']}
   Description: {o['desc']}
"""

        prompt += """

---

INSTRUCTIONS:
Step 1: Understand the user request
Step 2: Compare with available APIs
Step 3: Choose the best matching API

Rules:
- If NONE of the APIs match the request, return: NONE
- Return ONLY the API name or NONE
- No explanation
"""

        result = self.llm.invoke(prompt)

        api_name = result.content.strip()

        if api_name == "NONE":
            return None

        return api_name

    def run(self, question, phone="09123456789"):

        api_name = self.choose_api(question)

        # ❗ DEFAULT ANSWER (NO MATCH FOUND)
        if api_name is None:

            return {
                "selected_api": "NONE",
                "result": (
                    "I couldn't find a matching functionality "
                    "in the system for this request."
                )
            }

        # ❗ Safety check
        if api_name not in TOOL_MAP:

            return {
                "selected_api": "UNKNOWN",
                "result": "System error: invalid API selected."
            }

        result = TOOL_MAP[api_name](phone)

        return {
            "selected_api": api_name,
            "result": result
        }