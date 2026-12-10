"""AI/ML API client (OpenAI-compatible). Key is read from AIMLAPI_API_KEY (.env)."""
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

AIMLAPI_BASE_URL = "https://api.aimlapi.com/v1"
DEFAULT_MODEL = "alibaba/qwen3.7-max"


def get_client() -> OpenAI:
    api_key = os.environ.get("AIMLAPI_API_KEY")
    if not api_key:
        raise RuntimeError("AIMLAPI_API_KEY is not set (add it to .env)")
    return OpenAI(base_url=AIMLAPI_BASE_URL, api_key=api_key)


if __name__ == "__main__":
    resp = get_client().chat.completions.create(
        model=DEFAULT_MODEL,
        messages=[{"role": "user", "content": "Say hello"}],
        max_tokens=512,
    )
    print(resp.choices[0].message.content)
