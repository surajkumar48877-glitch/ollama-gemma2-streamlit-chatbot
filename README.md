# Ollama Gemma 2 Streamlit Chatbot

A simple chatbot built with Streamlit, LangChain, and Ollama. It uses the `gemma2:2b` model to answer questions.

## Requirements

- Python 3.9 or later
- [Ollama](https://ollama.com/) installed
- The `gemma2:2b` model

## Setup

Install Ollama, then download the model:

```bash
ollama pull gemma2:2b
```

Install the Python dependencies:

```bash
pip install langchain langchain-community streamlit langchain-ollama
```

Save your chatbot code as `app.py`. Make sure it imports the Ollama integration like this:

```python
from langchain_ollama import OllamaLLM
```

Run the chatbot:

```bash
streamlit run app.py
```

Open the local URL shown in the terminal to use the chatbot.

## Dependencies

```text
langchain
langchain-community
streamlit
langchain-ollama
langchain_text_splitters
```
