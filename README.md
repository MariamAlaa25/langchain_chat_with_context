# 🧠 Chat With Your Context Agent
> A smart context-aware conversational agent built with LangChain, FastAPI, and Gradio.

---

## 📌 Overview

**Chat With Your Context Agent** is an intelligent chatbot that doesn't just answer questions blindly — it first thinks about whether it has enough information to answer, and if not, it autonomously searches the web to find it.

Unlike simple chatbots that respond to every question the same way, this agent is **aware of whether the user gave it enough information**, and takes **autonomous steps** to improve its answers.

---

## 🧠 How It Works

The agent follows this decision flow on every user message:

```
User Message
      ↓
Tool 1 — ContextPresenceJudge
      ↓
  context_missing?
  ↓ yes                    ↓ no
Tool 2                  Tool 4 — ContextSplitter
WebSearchTool                    ↓
      ↓               Tool 3 — ContextRelevanceChecker
      ↓                    ↓ not_relevant → Tool 2
      └──────────────────┬─┘
                         ↓
                LLM gives final answer
```

---

## 🧰 Core Tools

| Tool | File | Role |
|------|------|------|
| 🕵️ ContextPresenceJudge | `tools/context_presence_judge.py` | Determines whether the user provided background context or just asked a question |
| 🌐 WebSearchTool | `tools/web_search_tool.py` | Searches Wikipedia to retrieve missing context |
| 🎯 ContextRelevanceChecker | `tools/context_relevance_checker.py` | Checks if the provided context is actually relevant to the question |
| ✂️ ContextSplitter | `tools/context_splitter.py` | Separates background information from the actual question |

---

## 📁 Project Structure

```
langchain_chat_with_context/
│
├── agent/
│   ├── llm_setup.py           # Sets up and returns the LLM (OpenRouter)
│   └── agent_runner.py        # Manual tool orchestration flow
│
├── tools/
│   ├── context_presence_judge.py     # Tool 1
│   ├── web_search_tool.py            # Tool 2
│   ├── context_relevance_checker.py  # Tool 3
│   └── context_splitter.py           # Tool 4
│
├── prompts/
│   ├── context_judge_prompt.txt          # Prompt for Tool 1
│   ├── relevance_checker_prompt.txt      # Prompt for Tool 3
│   └── context_splitter_prompt.txt       # Prompt for Tool 4
│
├── ui/
│   └── gradio_app.py          # Gradio chat interface
│
├── tests/
│   ├── test_tool1.py          # Tests for ContextPresenceJudge
│   ├── test_tool2.py          # Tests for WebSearchTool
│   ├── test_tool3.py          # Tests for ContextRelevanceChecker
│   └── test_tool4.py          # Tests for ContextSplitter
│
├── api.py                     # FastAPI backend
├── main.py                    # Terminal chat entry point
├── Dockerfile                 # Docker image configuration
├── docker-compose.yml         # Docker services configuration
├── requirements.txt           # Python dependencies
├── .env                       # API keys (never push this)
├── .gitignore                 # Files excluded from git
└── README.md                  
```

---

## 📄 File Descriptions

### `agent/llm_setup.py`
Sets up the LLM connection to OpenRouter. Reads the API key from the `.env` file and returns a `ChatOpenAI` instance pointed at OpenRouter's API endpoint. This file is imported by both `agent_runner.py` and the test files.

### `agent/agent_runner.py`
The brain of the application. Instead of using LangChain's built-in ReAct agent (which had parsing issues with smaller models), this file manually orchestrates the 4 tools in the correct order. It returns a `run_agent` function that takes a user message and returns a final answer.

### `tools/context_presence_judge.py`
Tool 1. Uses an LLM with a custom prompt to classify whether the user's message contains background context or is just a plain question. Returns either `context_provided` or `context_missing`.

### `tools/web_search_tool.py`
Tool 2. Uses the `wikipedia` Python package to search for relevant information when context is missing or irrelevant. Takes a search query and returns a 5-sentence Wikipedia summary.

### `tools/context_relevance_checker.py`
Tool 3. Takes the user's context and question and checks if the context is actually relevant to the question. Returns either `relevant` or `not_relevant`.

### `tools/context_splitter.py`
Tool 4. Takes a user message that mixes background information and a question, and separates them into two clean parts. Returns output in the format `CONTEXT: ... QUESTION: ...`.

### `prompts/`
Contains the prompt templates for Tools 1, 3, and 4. Each prompt is carefully designed with examples to guide the LLM toward outputting the correct format. Tool 2 (WebSearchTool) does not need a prompt as it directly calls the Wikipedia API.

### `api.py`
FastAPI backend that exposes a `/chat` POST endpoint. Accepts a JSON body with a `message` field and returns the agent's response. Also exposes a `/health` GET endpoint for health checks.

### `ui/gradio_app.py`
Gradio chat interface that calls the FastAPI `/chat` endpoint and displays the conversation. Includes example prompts to help users get started. Runs on port `7860`.

### `main.py`
Terminal-based entry point for running the chatbot directly in the command line without FastAPI or Gradio. Useful for quick testing and debugging.

### `Dockerfile`
Defines the Docker image for the application. Uses Python 3.11 slim, installs all dependencies from `requirements.txt`, copies the project files, and starts both FastAPI and Gradio together.

### `docker-compose.yml`
Defines the Docker services. Since the app uses OpenRouter (an online LLM), only one service is needed — the app itself. Reads environment variables from the `.env` file.

---

## ⚙️ Setup

### 1 — Clone the Repository
```bash
git clone https://github.com/MariamAlaa25/langchain_chat_with_context.git
cd langchain_chat_with_context
```

### 2 — Create a Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

### 3 — Install Dependencies
```bash
pip install -r requirements.txt
```

### 4 — Set Up Environment Variables
Create a `.env` file in the project root:
```
OPENROUTER_API_KEY=sk-or-your-key-here
API_URL=http://localhost:8000
```

Get your free OpenRouter API key from 👉 [openrouter.ai](https://openrouter.ai)

---

## 🧪 Running the Tests

Test each tool individually to verify it works correctly before running the full agent.

### Test Tool 1 — Context Presence Judge
```bash
python tests/test_tool1.py
```
Expected output:
```
Test 1: context_missing
Test 2: context_provided
```

### Test Tool 2 — Web Search Tool
```bash
python tests/test_tool2.py
```
Expected output:
```
Test 1: <Wikipedia summary about attention mechanism>
Test 2: <Wikipedia summary about Python>
```

### Test Tool 3 — Context Relevance Checker
```bash
python tests/test_tool3.py
```
Expected output:
```
Test 1: not_relevant
Test 2: relevant
```

### Test Tool 4 — Context Splitter
```bash
python tests/test_tool4.py
```
Expected output:
```
Test 1:
CONTEXT: I have been experiencing headaches every morning for the past week.
QUESTION: What could be causing this?
```

---

## 🚀 Running the App

### Option 1 — Terminal Chat (main.py)
Run the chatbot directly in your terminal without any UI:
```bash
python main.py
```
Type your message and press Enter. Type `exit` to quit.

Example session:
```
🤖 Chat With Your Context Agent
Type 'exit' to quit

You: What is attention mechanism?
[Tool 1] ContextPresenceJudge → context_missing
[Tool 2] WebSearchTool → ...
🤖 Answer: The attention mechanism is...
```

### Option 2 — FastAPI + Gradio (Local)
Run the full app with API and UI:

**Terminal 1 — Start FastAPI:**
```bash
uvicorn api:app --reload --port 8000
```

**Terminal 2 — Start Gradio:**
```bash
python ui/gradio_app.py
```

Then open:
- 🖥️ Gradio UI → [http://localhost:7860](http://localhost:7860)
- 📖 FastAPI Docs → [http://localhost:8000/docs](http://localhost:8000/docs)

### Option 3 — Docker
Run the full app inside a Docker container:
```bash
docker-compose up --build
```

Then open:
- 🖥️ Gradio UI → [http://localhost:7860](http://localhost:7860)
- 📖 FastAPI Docs → [http://localhost:8000/docs](http://localhost:8000/docs)

To stop Docker:
```bash
docker-compose down
```

---

## 💡 Example Inputs

### No Context Provided (triggers Web Search)
```
What is the transformer architecture?
What is the difference between supervised and unsupervised learning?
```

### Context Provided and Relevant (triggers Splitter + LLM)
```
I am building a chatbot using LangChain and it keeps losing memory between conversations. How can I add memory to it?

I have been working on a sentiment analysis project using BERT. My model is trained on movie reviews but when I test it on Twitter data the accuracy drops from 92% to 61%. Why is this happening?
```

### Context Provided but Irrelevant (triggers Web Search)
```
I love playing football on weekends. What is overfitting in machine learning?
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| LangChain | Tool orchestration and LLM chaining |
| OpenRouter | Free online LLM API (arcee-ai/trinity-large-preview) |
| Wikipedia | Free web search for missing context |
| FastAPI | REST API backend |
| Gradio | Chat user interface |
| Docker | Containerization and deployment |
| Python-dotenv | Environment variable management |

---

## 📝 API Reference

### POST `/chat`
Send a message to the agent.

**Request:**
```json
{
  "message": "What is attention mechanism?"
}
```

**Response:**
```json
{
  "response": "The attention mechanism is a technique in deep learning..."
}
```

### GET `/health`
Check if the API is running.

**Response:**
```json
{
  "status": "ok"
}
```


