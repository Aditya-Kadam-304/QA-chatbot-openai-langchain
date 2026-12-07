<div align="center">

# 🤖 Enhanced Q&A Chatbot with OpenAI & LangChain

**An interactive question-answering web app built with Streamlit, LangChain and OpenAI models, with LangSmith tracing for observability.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)
![LangSmith](https://img.shields.io/badge/LangSmith-Tracing-1C3C3C?style=for-the-badge)
![uv](https://img.shields.io/badge/uv-Package%20Manager-DE5FE9?style=for-the-badge)

</div>

---

## 🌐 Live Demo

<div align="center">

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://app-chatbot-openai-langchain.streamlit.app/)

**👉 [Try the app live here](https://app-chatbot-openai-langchain.streamlit.app/)**

*You'll need your own OpenAI API key to ask questions.*

</div>

---

## 📖 Overview

This project is a lightweight, configurable **Q&A chatbot**. A user types a question in the browser and gets a short, informative answer from an OpenAI large language model.

What sets it apart from a basic chatbot is that **everything is configurable at runtime from the sidebar**: the OpenAI API key, the model, the temperature and the maximum response length. You never need to hard-code an API key or edit the code to try a different model. Every request can also be **traced in LangSmith**, so you can inspect prompts, responses, latency and token usage.

The app is built with **LangChain Expression Language (LCEL)**, which composes the prompt, the model and the output parser into one clean, readable pipeline.

---

## ✨ Features

- 🔑 **Bring your own API key.** The OpenAI key is entered securely in the sidebar (masked input) and is never stored in the code.
- 🧠 **Model selection.** Pick which OpenAI model answers your question from a dropdown.
- 🌡️ **Temperature control.** A slider from `0.0` (focused, deterministic) to `1.0` (creative, varied).
- 📏 **Max tokens control.** A slider from `50` to `300` limits how long the answer can be.
- ⛓️ **LCEL pipeline.** `prompt | llm | output_parser` is a modern, composable LangChain design.
- 📊 **LangSmith tracing.** Every chain run is logged for debugging and monitoring.
- 🔒 **Secrets kept out of Git.** Environment variables load from a `.env` file, which is excluded by `.gitignore`.

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Language** | Python 3.10+ | Core application logic |
| **Frontend / UI** | [Streamlit](https://streamlit.io/) | Interactive web interface and sidebar controls |
| **LLM Framework** | [LangChain](https://www.langchain.com/) (`langchain-core`, `langchain-openai`) | Prompt templating, chaining and output parsing |
| **LLM Provider** | [OpenAI API](https://platform.openai.com/) | Generating answers |
| **Observability** | [LangSmith](https://smith.langchain.com/) | Tracing and monitoring chain runs |
| **Config** | `python-dotenv` | Loading environment variables from `.env` |
| **Environment** | [uv](https://github.com/astral-sh/uv) | Fast virtual environment and package management |

---

## 🏗️ Architecture

```mermaid
flowchart LR
    A[👤 User] -->|Question| B[Streamlit UI]
    S[⚙️ Sidebar<br/>API Key · Model<br/>Temperature · Max Tokens] --> C
    B --> C[ChatPromptTemplate]
    C --> D[ChatOpenAI LLM]
    D --> E[StrOutputParser]
    E -->|Answer| B
    C -. trace .-> L[(LangSmith)]
    D -. trace .-> L
    E -. trace .-> L
```

### How it works

1. **The user enters settings** in the sidebar: an OpenAI API key, a model, a temperature and a max-token limit.
2. **The user asks a question** in the main text box.
3. **The prompt is built.** A `ChatPromptTemplate` combines a fixed system instruction with the user's question:
   > *System:* "You are a helpful assistant. Please respond to the user question in a concise and informative manner."
   > *User:* "Question: {question}"
4. **The chain runs.** The prompt goes to `ChatOpenAI` with the chosen settings, and the raw model output is converted to plain text by `StrOutputParser`:
   ```python
   chain = prompt | llm | output_parser
   answer = chain.invoke({"question": question})
   ```
5. **The answer is shown** in the Streamlit app.
6. **The run is traced.** In the background, LangSmith records the full run under the project **"Q&A Chatbot with OPENAI"**.

---

## 📁 Project Structure

```
QA-chatbot-openai-langchain/
├── .venv/               # Virtual environment (ignored by Git)
├── .env                 # Your secret keys (ignored by Git)
├── .gitignore           # Files and folders Git should ignore
├── app.py               # Main Streamlit application
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.10+**
- **[uv](https://github.com/astral-sh/uv)**. Install it with:
  ```bash
  # Windows (PowerShell)
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

  # macOS / Linux
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
- An **OpenAI API key**: [get one here](https://platform.openai.com/api-keys)
- A **LangSmith API key** (optional, for tracing): [get one here](https://smith.langchain.com/)

### 1. Clone the repository

```bash
git clone https://github.com/Aditya-Kadam-304/QA-chatbot-openai-langchain.git
cd QA-chatbot-openai-langchain
```

### 2. Create and activate a virtual environment

```bash
uv venv
```

```bash
# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 4. Set up environment variables

Create a file named `.env` in the project root:

```env
LANGCHAIN_API_KEY=your_langsmith_api_key_here
```

> 💡 The **OpenAI API key does not go in `.env`**. You enter it in the app's sidebar at runtime.

### 5. Run the app

```bash
streamlit run app.py
```

The app opens automatically at **http://localhost:8501**.

---

## 💡 Usage

1. Paste your **OpenAI API key** into the sidebar.
2. **Select a model** from the dropdown.
3. Adjust **Temperature** and **Max Tokens** if you want to.
4. Type your question in the **"You:"** box and press **Enter**.
5. Read the answer, then open your **LangSmith dashboard** to see the trace.

### ⚙️ Settings Explained

| Setting | Range | Default | Effect |
|---|---|---|---|
| **Temperature** | `0.0` – `1.0` | `0.7` | Lower values give focused, consistent answers. Higher values give more creative, varied ones. |
| **Max Tokens** | `50` – `300` | `150` | The maximum length of the generated answer. |

---

## 🧩 Troubleshooting

| Problem | Cause | Fix |
|---|---|---|
| `TypeError: str expected, not NoneType` | The variable name in `.env` doesn't match the one in `os.getenv()` | Check that `.env` contains `LANGCHAIN_API_KEY` spelled exactly as in `app.py` |
| "Model deprecated" or "model not found" | OpenAI has retired the selected model | Choose a current model from the [OpenAI models page](https://platform.openai.com/docs/models) |
| `AuthenticationError` | The OpenAI API key is invalid or missing | Re-enter a valid key in the sidebar |
| No traces in LangSmith | The LangSmith key is missing or wrong | Check `LANGCHAIN_API_KEY` in `.env` |

---

## 🔮 Future Improvements

- [ ] **Conversation memory** so the bot keeps context across multiple questions
- [ ] **Streaming responses** so tokens appear as they are generated
- [ ] **Chat-style UI** with `st.chat_message` and `st.chat_input`
- [ ] **Support for open-source models** through Ollama or Groq

---

<div align="center">

⭐ If you found this project useful, consider giving it a star!

</div>
