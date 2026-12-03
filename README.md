# Ollama Gemma 2 Streamlit Chatbot

A beginner project that runs a local Gemma 2 chatbot with Ollama, LangChain, and Streamlit. The project also includes a Streamlit widgets demo and a Jupyter notebook for searching a C++ question-and-answer text file.

## Project contents

- `app.py` — Streamlit chatbot connected to the local `gemma2:2b` Ollama model.
- `streamlitControlls.py` — Streamlit widgets and CSV upload demo.
- `CppData.txt` — C++ notes and interview questions used by the notebook.
- `cppQ&A.ipynb` — notebook that loads the C++ text, splits it into chunks, creates embeddings, stores them in FAISS, and searches for relevant chunks.
- `requirements.txt` — Python package list. See the installation note below before using it.

## Requirements

- Python 3.10 or later
- [Ollama](https://ollama.com/download)
- The Gemma 2 model downloaded in Ollama

## Setup

Open a terminal in the project folder and create a virtual environment:

### Windows PowerShell

```powershell
cd E:\Day_1_Project
python -m venv MyEnv
.\MyEnv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt instead:

```cmd
cd /d E:\Day_1_Project
MyEnv\Scripts\activate.bat
```

Install the Python packages:

```bash
python -m pip install streamlit pandas langchain langchain-community langchain-ollama langchain-text-splitters faiss-cpu langchain-huggingface sentence-transformers jupyter ipykernel
```

> The current `requirements.txt` contains `streamlist`, which is a typo. The package is named `streamlit`. If you want to install from that file, replace `streamlist` with `streamlit` first.

## Download the Ollama model

Make sure Ollama is installed, then run:

```bash
ollama pull gemma2:2b
```

You can check that the model is available with:

```bash
ollama list
```

Ollama usually runs in the background after installation. If it is not running, start it in a separate terminal:

```bash
ollama serve
```

## Run the chatbot

With the virtual environment active and from the project folder, run:

```bash
python -m streamlit run app.py
```

Open the **Local URL** printed in the terminal, usually:

```text
http://localhost:8501
```

Enter a question in the text box to get a response from the local Gemma 2 model.

## Run the Streamlit controls demo

```bash
python -m streamlit run streamlitControlls.py
```

The demo shows Streamlit text, buttons, form controls, and CSV upload. The CSV upload feature uses pandas.

## Run the C++ Q&A notebook

Start Jupyter from the project folder:

```bash
jupyter notebook
```

Open `cppQ&A.ipynb` and run its cells from top to bottom. Keep `CppData.txt` in the same folder as the notebook.

The notebook loads the text, splits it into chunks, creates embeddings with `sentence-transformers/all-MiniLM-L6-v2`, saves them in a FAISS vector store, and retrieves chunks relevant to a typed question.

## Troubleshooting

### Ollama connection or model error

Confirm Ollama is running and that the model is installed:

```bash
ollama list
ollama run gemma2:2b
```

### `No module named ...`

Activate the project virtual environment and install the missing package into that environment using:

```bash
python -m pip install PACKAGE_NAME
```

For example:

```bash
python -m pip install streamlit
```

### Windows blocks a package DLL

Some packages used here, including pandas and PyTorch, include compiled DLL files. If Windows reports that an Application Control policy blocked a DLL, the package may fail to import even when installation succeeded. Check Windows Security or the CodeIntegrity Operational log to identify the block. Do not disable security controls to work around it.

The C++ notebook's Hugging Face embeddings require PyTorch through `sentence-transformers`. If PyTorch cannot load, the embedding and FAISS notebook steps will not run until that Windows block is resolved.

## Notes

- `app.py` currently uses LangChain's `Ollama` integration from `langchain_community`.
- The notebook performs similarity search over the supplied C++ text; it does not generate a chatbot answer from the retrieved chunks.
- Keep Ollama running while using the chatbot.
