from langchain_nvidia_ai_endpoints import ChatNVIDIA
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatNVIDIA(
    model="qwen/qwen3-next-80b-a3b-thinking",
    api_key=os.getenv("NVIDIA_API_KEY")
)