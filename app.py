from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_messages(
    [
        ("system",'you are helpful assistant,please respond to the question asked'),
        ("user","Question:{question}")
    ]
)

# streamlist framework
st.title("This is My First Chatbot using Ollama and Gemma2:2b")
input_text = st.text_input("Ask Question to My GPT")

# ollama model integration
llm = Ollama(model="gemma2:2b")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({'question':input_text}))
