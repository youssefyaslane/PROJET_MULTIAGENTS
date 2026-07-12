API_KEY = ""
OPENAI_API_KEY = ""
TWILIO_SID = ""
TWILIO_TOKEN = ""
TWILIO_FROM = ""
MONGO_URI = "mongodb://localhost:27017"


LANGSMITH_ENDPOINT="https://api.smith.langchain.com"
LANGSMITH_API_KEY=""
LANGSMITH_PROJECT=""

import os

os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = ""  # ← ta clé LangSmith ici
os.environ["LANGCHAIN_PROJECT"] = "orange-agent"
