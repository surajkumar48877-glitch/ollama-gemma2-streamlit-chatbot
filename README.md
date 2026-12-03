# Ollama Gemma2 Streamlit Chatbot

A simple chatbot built with Streamlit and LangChain that answers questions using the `gemma2:2b` model through Ollama.

## Requirements

- Python 3.9 or later
- [Ollama](https://ollama.com/) installed
- The Gemma 2 2B model pulled locally

## Setup

Pull the model:

```bash
ollama pull gemma2:2b
```

Install the Python dependencies:

```bash
pip install streamlit langchain-community langchain-core
```

Save your chatbot code as `app.py`, then run:

```bash
streamlit run app.py
```

Open the local URL shown in the terminal to chat with the model.
