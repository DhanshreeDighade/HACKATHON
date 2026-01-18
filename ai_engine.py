# import requests

# OLLAMA_URL = "http://localhost:11434/api/generate"
# MODEL = "llama3.2:1b"

# # 🔹 Common Ollama call
# def ask_ollama(prompt):
#     response = requests.post(
#         OLLAMA_URL,
#         json={
#             "model": MODEL,
#             "prompt": prompt,
#             "stream": False
#         }
#     )

#     if response.status_code == 200:
#         return response.json().get("response", "")
#     else:
#         return "❌ Ollama not responding"


# # 🔹 Generate EXACT 2 interview questions
# def generate_questions(skills, interest):
#     prompt = f"""
#     Generate exactly 2 technical interview questions.
#     Skills: {skills}
#     Interest: {interest}
#     Number them clearly.
#     """

#     text = ask_ollama(prompt)

#     questions = [q.strip() for q in text.split("\n") if q.strip()]
#     return questions[:2]


# # 🔹 Evaluate student answer
# def evaluate_answer(question, answer):
#     prompt = f"""
#     You are an AI interviewer.

#     Question:
#     {question}

#     Student Answer:
#     {answer}

#     Give output in EXACT format:
#     Score: X/5
#     Feedback: short constructive feedback
#     """

#     return ask_ollama(prompt)


# # 🔹 Training Path Recommendation
# def recommend_training_path(skills, interest):
#     prompt = f"""
#     Student Skills: {skills}
#     Student Interest: {interest}

#     Suggest:
#     1. Industry training roadmap
#     2. Required tools
#     3. Learning tips
#     4. Career suggestions
#     """

#     return ask_ollama(prompt)



import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:1b"

def ask_ollama(prompt):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    if response.status_code == 200:
        return response.json()["response"]
    else:
        return "Ollama error"

# ✅ ADD THIS FUNCTION (IMPORTANT)
def chat_with_ai(message):
    prompt = f"""
    You are an AI mentor for students.
    Answer clearly and professionally.

    Question:
    {message}
    """
    return ask_ollama(prompt)

def generate_questions(skills, interest):
    prompt = f"""
    Generate exactly 2 technical interview questions
    based on:
    Skills: {skills}
    Interest: {interest}
    Number them.
    """
    text = ask_ollama(prompt)
    return [q for q in text.split("\n") if q.strip()][:2]

def evaluate_answer(question, answer):
    prompt = f"""
    You are an AI interviewer.

    Question:
    {question}

    Student Answer:
    {answer}

    Give output ONLY in format:
    Score: X/5
    Feedback: short feedback
    """
    return ask_ollama(prompt)

def recommend_training_path(skills, interest):
    prompt = f"""
    Student Skills: {skills}
    Student Interest: {interest}

    Suggest:
    1. Industry training roadmap
    2. Required tools
    3. Learning tips
    4. Career suggestions
    """
    return ask_ollama(prompt)

