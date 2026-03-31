import wikipedia
from langchain_core.tools import Tool

def web_search(query: str) -> str:
    try:
        result = wikipedia.summary(query, sentences=5)
        return result
    except wikipedia.exceptions.DisambiguationError as e:
        return wikipedia.summary(e.options[0], sentences=5)
    except Exception as e:
        return f"Search failed: {str(e)}"

WebSearchTool = Tool.from_function(
    func=web_search,
    name="WebSearchTool",
    description="Searches Wikipedia to retrieve context when the user hasn't provided any. Input should be a short search query."
)