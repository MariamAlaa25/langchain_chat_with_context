import sys
sys.path.append(".") # returns to the main directory (langchain chat with context) so for any imports from other files in other folders ,it can get it

from dotenv import load_dotenv
load_dotenv()

from agent.agent_runner import build_agent

def main():
    run_agent = build_agent()

    print("\n🤖 Chat With Your Context Agent")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        try:
            response = run_agent(user_input)
            print(f"\n🤖 Answer: {response}\n")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()