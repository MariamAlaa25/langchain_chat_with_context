import sys
sys.path.append(".")
from agent.llm_setup import get_llm
from tools.context_presence_judge import build_context_presence_tool

llm = get_llm()
tool = build_context_presence_tool(llm)

# Test 1 — no context
result1 = tool.run("What is attention mechanism?")
print("Test 1:", result1) 
# Test 2 — with context
result2 = tool.run("Transformers use self-attention to process sequences. How does this help in translation?")
print("Test 2:", result2) 