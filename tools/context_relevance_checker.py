from langchain_core.tools import Tool
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

def build_relevance_checker_tool(llm):
    # Step 1 — Load the prompt file
    prompt_path = os.path.join("prompts", "relevance_checker_prompt.txt")
    prompt = PromptTemplate(
        input_variables=["context", "question"],
        template=open(prompt_path).read()
    )

    # Step 2 — Build the chain
    # prompt formats the input → llm thinks → StrOutputParser cleans the output
    chain = prompt | llm | StrOutputParser()

    # Step 3 — The actual function the tool will call
    def check_relevance(input_str: str) -> str:
        # The agent passes input as one string in this format:
        # "CONTEXT: ... QUESTION: ..."
        # So we split it into two parts
        parts = input_str.split("QUESTION:")
        context = parts[0].replace("CONTEXT:", "").strip()
        question = parts[1].strip() if len(parts) > 1 else ""

        # Pass both parts to the chain
        result = chain.invoke({
            "context": context,
            "question": question
        })

        # Clean the output — search for keyword anywhere in response
        result = result.strip().lower()
        if "not_relevant" in result:
            return "not_relevant"
        elif "relevant" in result:
            return "relevant"
        else:
            return "not_relevant"  # safe default

    # Step 4 — Wrap the function in a LangChain Tool
    return Tool.from_function(
        func=check_relevance,
        name="ContextRelevanceChecker",
        description=(
            "Checks if the provided context is relevant to the question. "
            "Input format must be: 'CONTEXT: <context> QUESTION: <question>'"
        )
    )
