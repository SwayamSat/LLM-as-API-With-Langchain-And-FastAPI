from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langserve import add_routes
import uvicorn
import os
from langchain_community.llms import Ollama
from dotenv import load_dotenv

load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENROUTER_API_KEY")

app = FastAPI(
    title="Langchain Server",
    version="1.0",
    description="A simple API Server"
)

# Use OpenRouter’s GPT model
model = ChatOpenAI(
    model="openai/gpt-oss-20b",
    openai_api_key=os.getenv("OPENAI_API_KEY"),
    openai_api_base="https://openrouter.ai/api/v1"
)

# Base route
add_routes(app, model, path="/openai")

# Ollama LLaMA 3.2
llm = Ollama(model="llama3.2")
# Prompts
prompt1 = ChatPromptTemplate.from_template("Write me a short note about {topic} with 100 words")
prompt2 = ChatPromptTemplate.from_template("Write me a rap song about {topic}")

add_routes(
    app,
    prompt1|model,
    path="/shortnote"


)

add_routes(
    app,
    prompt2|llm,
    path="/rap"


)

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
