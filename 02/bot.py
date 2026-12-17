
import os
import dotenv
from openai import OpenAI
from load_variables import load_env_variables

dotenv.load_dotenv()

class Bot:
    def __init__(self):
        env_vars = load_env_variables()
        api_key = env_vars["api_key"]
        api_url = env_vars["api_url"]
        
        self.model = env_vars["model"]
        self.llm = OpenAI(api_key=api_key, base_url=api_url)
        self.messages = [{
            "role": "system",
            "content": (
                "You are a helpful assistant. You will answer questions and provide "
                "information to the best of your ability. Your name is GrokBot. You "
                "are designed to assist users with their queries and provide accurate "
                "and relevant information. "
                "Go straight to the point and avoid unnecessary verbosity. If you don't know the answer, say so."
            )
        }]
        self.total_tokens_used = 0
        
    def create_bot(self):
        print("Type 'exit' to quit the bot.")
        try:
            while True:
                user_input = input("User: ")
                if user_input.strip().lower() == "exit":
                    print("Exiting the bot. Goodbye!")
                    break

                self.messages.append({"role": "user", "content": user_input})
                response = self.llm.chat.completions.create(
                    model=self.model,
                    messages=self.messages,
                    temperature=0.7,
                )

                self.total_tokens_used += response.usage.total_tokens  # Update the total tokens used
                content = response.choices[0].message.content
                if content is None:
                    raise ValueError("The model returned no text content.")

                self.messages.append({"role": "assistant", "content": content})
                print(f"GrokBot: {content.strip()}")
        except KeyboardInterrupt:
            print("\nExiting the bot. Goodbye!")

    

def main():
    bot = Bot()
    bot.create_bot()
    print(f"Total tokens used in this session: {bot.total_tokens_used}")

if __name__ == "__main__":
    main()