
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "phi3"

def generate_question(skills, interest):
    prompt = f"""
You are an AI interviewer.
Candidate skills: {skills}
Interest domain: {interest}

Ask ONE technical interview question only.
"""

    r = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    return r.json()["response"]


def evaluate_answer(question, answer):
    prompt = f"""
You are an AI interviewer.

Question:
{question}

Student Answer:
{answer}

Give:
Score out of 5
Short feedback
"""

    r = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    return r.json()["response"]
