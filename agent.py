from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def run_agent():
    print("🤖 Free AI Agent (Groq Llama 3) Ready!")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are helpful & intelligent personal AI agent."},
                {"role": "user", "content": user_input}
            ]
        )

        print("Bot:", response.choices[0].message.content)


run_agent()
