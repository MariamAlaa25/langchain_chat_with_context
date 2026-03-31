from langchain_core.tools import Tool
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

def build_context_presence_tool(llm):
    prompt_path = os.path.join("prompts", "context_judge_prompt.txt")
    prompt = PromptTemplate.from_template(
        open(prompt_path).read()
    )

    chain = prompt | llm | StrOutputParser()

    def judge_context(input_str: str) -> str:
        result = chain.invoke({"input": input_str})
        result = result.strip().lower()

        # Model returns full explanation, just search for the keyword anywhere in it
        if "context_provided" in result:
            return "context_provided"
        elif "context_missing" in result:
            return "context_missing"
        else:
            return "context_missing"  

    return Tool.from_function(
        func=judge_context,
        name="ContextPresenceJudge",
        description=(
            "Use this tool FIRST on every user message. "
            "It checks if the user provided background context or just asked a question. "
            "Returns 'context_provided' or 'context_missing'."
        )
    )