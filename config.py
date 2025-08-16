import os
from dotenv import load_dotenv
load_dotenv()

def require_env(name: str) -> str:
    v = os.getenv(name)
    if not v:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return v

PHI_API_KEY = require_env("PHI_API_KEY")
OPENAI_API_KEY = require_env("OPENAI_API_KEY") 
