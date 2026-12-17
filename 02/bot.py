
import os
import dotenv
from openai import OpenAI

dotenv.load_dotenv()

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

def load_bot_config() -> dict:
    # Load environment variables
    env_vars = load_env_variables()

    # Use the environment variables in your bot logic
    api_key = env_vars["api_key"]
    api_url = env_vars["api_url"]
    model = env_vars["model"]

    llm = OpenAI(api_key=api_key, base_url=api_url)

    return {
        "llm": llm,
        "model": model
    }

total_tokens_used = 0
def create_bot():
    global total_tokens_used  # Declare the variable as global to modify it within the function
    # Load bot configuration
    config = load_bot_config()
    llm = config["llm"]
    model = config["model"]
    messages = [{
        "role": "system",
        "content": (
            "You are a helpful assistant. You will answer questions and provide "
            "information to the best of your ability. Your name is GrokBot. You "
            "are designed to assist users with their queries and provide accurate "
            "and relevant information. "
            "Go straight to the point and avoid unnecessary verbosity. If you don't know the answer, say so."
        )
    }]

    print("Type 'exit' to quit the bot.")
    try:
        while True:
            user_input = input("User: ")
            if user_input.strip().lower() == "exit":
                print("Exiting the bot. Goodbye!")
                break

            messages.append({"role": "user", "content": user_input})
            response = llm.chat.completions.create(
                model=model,
                messages=messages,
                temperature=0.7,
            )

            total_tokens_used = response.usage.total_tokens  # Update the total tokens used
            content = response.choices[0].message.content
            if content is None:
                raise ValueError("The model returned no text content.")

            messages.append({"role": "assistant", "content": content})
            print(f"GrokBot: {content.strip()}")
    except KeyboardInterrupt:
        print("\nExiting the bot. Goodbye!")


def main():
    create_bot()
    print(f"Total tokens used in this session: {total_tokens_used}")

if __name__ == "__main__":
    main()