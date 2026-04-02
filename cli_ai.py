# cli_ai.py

import requests

class LocalLLM:
    def __init__(self, model="mistral"):
        self.model = model
        self.url = "http://localhost:11434/api/generate"

    def generate(self, prompt):
        try:
            response = requests.post(
                self.url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False
                }
            )

            if response.status_code == 200:
                return response.json()["response"]
            else:
                return "⚠️ Error from model"

        except Exception as e:
            return f"⚠️ Connection error: {str(e)}"


def main():
    llm = LocalLLM()

    print("\n🧠 AI Assistant Ready (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("👋 Exiting...")
            break

        # Simple system prompt
        prompt = f"""
You are a helpful medical assistant AI.

Rules:
- Do NOT diagnose diseases
- Give general safe information
- If unsure, say consult a doctor

User Question:
{user_input}

Answer:
"""

        response = llm.generate(prompt)

        print(f"\nAI: {response}\n")


if __name__ == "__main__":
    main()