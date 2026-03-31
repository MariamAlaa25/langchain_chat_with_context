import sys
sys.path.append(".")

from dotenv import load_dotenv
load_dotenv()

from agent.llm_setup import get_llm
from tools.context_relevance_checker import build_relevance_checker_tool

llm = get_llm()
tool = build_relevance_checker_tool(llm)

# Test 1
result1 = tool.run("CONTEXT: I like cats and dogs QUESTION: What is gradient descent?")
print("Test 1:", result1) 

# Test 2
result2 = tool.run("CONTEXT: Neural networks learn by adjusting weights during training QUESTION: How does backpropagation work?")
print("Test 2:", result2)  