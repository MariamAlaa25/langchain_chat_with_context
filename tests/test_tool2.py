import sys
sys.path.append(".")

from tools.web_search_tool import WebSearchTool

# Test 1 — clear topic
result1 = WebSearchTool.run("attention mechanism transformers")
print("Test 1:", result1[:500])  # print first 200 chars only

# Test 2 — ambiguous topic
result2 = WebSearchTool.run("python programming language")
print("Test 2:", result2[:500])