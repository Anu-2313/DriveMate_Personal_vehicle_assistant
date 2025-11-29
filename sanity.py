import os

import openai

import streamlit
import langchain
import langchain_core
import langchain_community
import tiktoken
import chromadb


print("Python version:", os.sys.version.splitlines()[0])
print("OPENAI_API_KEY present?", bool(os.getenv("OPENAI_API_KEY")))
print("Packages loaded ok ✅")
