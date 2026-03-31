from langchain_core.tools import Tool
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

def build_context_splitter_tool(llm):
    # Step 1 — Load the prompt
    prompt_path = os.path.join("prompts", "context_splitter_prompt.txt")
    prompt = PromptTemplate.from_template(
        open(prompt_path).read()
    )

    # Step 2 — Build the chain
    chain = prompt | llm | StrOutputParser()

    # Step 3 — The function the tool will call
    def split_context(input_str: str) -> str:
        result = chain.invoke({"input": input_str})
        result = result.strip()

        # Validate output contains both parts
        if "CONTEXT:" in result and "QUESTION:" in result:
            return result
        else:
            # If model didn't follow format, return a safe default
            return f"CONTEXT: \nQUESTION: {input_str}"

    # Step 4 — Wrap in a LangChain Tool
    return Tool.from_function(
        func=split_context,
        name="ContextSplitter",
        description=(
            "Splits a user message into background context and the actual question. "
            "Use this when context is provided and relevant. "
            "Returns output in format: 'CONTEXT: <context> QUESTION: <question>'"
        )
    )