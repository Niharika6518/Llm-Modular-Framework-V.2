from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()  

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_llm_output(prompt: str) -> str:
    """
    Sends prompt to Groq LLM and returns raw output
    """

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        output = response.choices[0].message.content.strip()
        return output

    except Exception as e:
        print(f"[LLM ERROR]: {e}")
        return "error"