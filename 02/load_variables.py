
import os


def load_env_variables() -> dict:

    if not os.getenv("GROK_API_KEY"):
        raise ValueError("GROK_API_KEY is not set in the environment variables.")
    if not os.getenv("GROK_API_URL"):
        raise ValueError("GROK_API_URL is not set in the environment variables.")
    if not os.getenv("GROK_MODEL"):
        raise ValueError("GROK_MODEL is not set in the environment variables.")

    # Retrieve the API key and URL from environment variables
    api_key = os.getenv("GROK_API_KEY")
    api_url = os.getenv("GROK_API_URL")
    model = os.getenv("GROK_MODEL")

    return {
        "api_key": api_key,
        "api_url": api_url,
        "model": model
    }
