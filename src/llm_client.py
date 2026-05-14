import requests
import os
from dotenv import load_dotenv

load_dotenv()


class LLMClient:

    def __init__(self):
        self.url = os.getenv(
            "OLLAMA_URL",
            "http://localhost:11434/api/chat"
        )

        self.model = os.getenv(
            "MODEL",
            "gpt-oss:120b"
        )

    def chat(self, prompt, system="", temp=0.1, max_tokens=500):

        payload = {
            "model": self.model,

            "messages": [
                {
                    "role": "system",
                    "content": system
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            "stream": False,

            "options": {
                "temperature": temp,
                "num_predict": max_tokens
            }
        }

        try:

            response = requests.post(
                self.url,
                json=payload
            )

            data = response.json()

            print(data)

            if "message" in data:

                resposta = data["message"]["content"]

            elif "response" in data:

                resposta = data["response"]

            else:

                resposta = str(data)

            return {
                "resposta": resposta,
                "tokens_prompt": len(prompt.split()),
                "tokens_resposta": len(resposta.split())
            }

        except Exception as e:

            return {
                "resposta": f"Erro: {e}",
                "tokens_prompt": 0,
                "tokens_resposta": 0
            }