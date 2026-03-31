import sys
sys.path.append(".")

from dotenv import load_dotenv
load_dotenv()

from agent.llm_setup import get_llm
from tools.context_splitter import build_context_splitter_tool

llm = get_llm()
tool = build_context_splitter_tool(llm)

# Test 1 
result1 = tool.run(
    "I have been experiencing headaches every morning for the past week. What could be causing this?"
)
print("Test 1:")
print(result1)

print("---")

# Test 2 
result2 = tool.run(
    "I am building a REST API using FastAPI and getting a 422 error on my POST endpoint. How do I fix this?"
)
print("Test 2:")
print(result2)

print("---")

# Test 3
result3 = tool.run(
    "My machine learning model has 98% training accuracy but only 60% validation accuracy. What should I do?"
)
print("Test 3:")
print(result3)
