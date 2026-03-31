import gradio as gr
import requests
import os

API_URL = os.getenv("API_URL", "http://localhost:8000")

def chat(message):
    try:
        res = requests.post(
            f"{API_URL}/chat",
            json={"message": message},
            timeout=60
        )
        return res.json().get("response", "Something went wrong.")
    except Exception as e:
        return f"Error: {str(e)}"

demo = gr.ChatInterface(
    fn=chat,
    title="🧠 Chat With Your Agent",
    description="Ask anything. I'll find the context if you don't provide it.",
    examples=[
        "What is attention mechanism?",
        "I am building a chatbot using LangChain and it keeps losing memory between conversations. How can I add memory to it?",
        "I love football. What is gradient descent?",
    ]
)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)