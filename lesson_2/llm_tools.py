import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

load_dotenv('.env')

API_KEY = os.getenv("OPEN_ROUTER_API")

llm = ChatOpenAI(
    model="gpt-4o",
    api_key=API_KEY,
    base_url="https://openrouter.ai/api/v1",
)