import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

from agent.llm_setup import get_llm
from tools.context_presence_judge import build_context_presence_tool
from tools.web_search_tool import WebSearchTool
from tools.context_relevance_checker import build_relevance_checker_tool
from tools.context_splitter import build_context_splitter_tool

load_dotenv()

def build_agent():
    llm = get_llm()

    tools = {
        "ContextPresenceJudge": build_context_presence_tool(llm),
        "WebSearchTool": WebSearchTool,
        "ContextRelevanceChecker": build_relevance_checker_tool(llm),
        "ContextSplitter": build_context_splitter_tool(llm),
    }

    def run_agent(user_input: str) -> str:

        # Step 1 — Check if context is present
        presence = tools["ContextPresenceJudge"].run(user_input)
        print(f"\n[Tool 1] ContextPresenceJudge → {presence}")

        if "context_missing" in presence:
            # Step 2a — Extract clean search query
            query_prompt = f"""Extract only the main topic or question from this message as a short search query of 3-5 words.
Output ONLY the search query, nothing else.

Message: {user_input}
Search query:"""

            query = llm.invoke(query_prompt)
            if hasattr(query, "content"):
                query = query.content.strip()
            else:
                query = str(query).strip()

            print(f"[Search Query] → {query}")

            # Step 2b — Search the web
            search_result = tools["WebSearchTool"].run(query)
            print(f"[Tool 2] WebSearchTool → {search_result[:100]}...")

            context = search_result
            question = user_input

        else:
            # Step 2c — Split user input into context and question
            split_result = tools["ContextSplitter"].run(user_input)
            print(f"[Tool 4] ContextSplitter → {split_result}")

            # Parse split result
            parts = split_result.split("QUESTION:")
            context = parts[0].replace("CONTEXT:", "").strip()
            question = parts[1].strip() if len(parts) > 1 else user_input

            # Step 2d — Check if context is relevant to the question
            relevance_input = f"CONTEXT: {context} QUESTION: {question}"
            relevance = tools["ContextRelevanceChecker"].run(relevance_input)
            print(f"[Tool 3] ContextRelevanceChecker → {relevance}")

            if "not_relevant" in relevance:
                # Step 2e — Context irrelevant, search the web using question only
                search_result = tools["WebSearchTool"].run(question)
                print(f"[Tool 2] WebSearchTool → {search_result[:100]}...")
                context = search_result

        # Step 3 — Generate final answer using context + question
        final_prompt = f"""You are a helpful assistant.
Using the context below, answer the question clearly and concisely.

Context: {context}
Question: {question}

Answer:"""

        answer = llm.invoke(final_prompt)
        if hasattr(answer, "content"):
            return answer.content
        return str(answer)

    return run_agent
