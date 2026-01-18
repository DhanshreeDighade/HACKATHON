
    
# # import requests
# # OLLAMA_URL = "http://localhost:11434/api/generate"
# # MODEL = "llama3.2:1b"


# # # 🔹 Common function (IMPORTANT)
# # def ask_ollama(prompt):
# #     url="http://localhost:11434/api/generate"
# #     response = requests.post(
# #         OLLAMA_URL,
# #         json={
# #             "model":"llama3.2:1b" ,
# #             "prompt": prompt,
# #             "stream": False
# #         }
# #     )

# #     if response.status_code == 200:
# #         return response.json()["response"]
# #     else:
# #         return "Ollama error"



# # def generate_questions(skills, interest):
# #     prompt = f"""
# #     Generate exactly 2 technical interview questions.
# #     Do NOT add explanation.
# #     Do NOT add introduction.
# #     Just list questions.

# #     Skills: {skills}
# #     Interest: {interest}
# #     """

# #     text = ask_ollama(prompt)

# #     lines = text.split("\n")
# #     questions = []

# #     for line in lines:
# #         line = line.strip()
# #         if line and ("?" in line):
# #             questions.append(line)

# #     return questions[:2]




# # # 🔹 Evaluate answer
# # def evaluate_answer(question, answer):
# #     prompt = f"""
# #     You are an AI interviewer.

# #     Question:
# #     {question}

# #     Student Answer:
# #     {answer}

# #     Give output in this format ONLY:
# #     Score: X/5
# #     Feedback: short feedback
# #     """

# #     return ask_ollama(prompt)


# # # 🔹 Industry Training Path
# # def recommend_training_path(skills, interest):
# #     prompt = f"""
# #     Student Skills: {skills}
# #     Student Interest: {interest}

# #     Suggest:
# #     1. Industry training roadmap
# #     2. Required tools
# #     3. Learning tips
# #     4. Career suggestions
# #     """

# #     return ask_ollama(prompt)

# import requests

# OLLAMA_URL = "http://localhost:11434/api/generate"
# MODEL = "llama3.2:1b"

# def ask_ollama(prompt):
#     r = requests.post(
#         OLLAMA_URL,
#         json={
#             "model": MODEL,
#             "prompt": prompt,
#             "stream": False
#         }
#     )
#     return r.json()["response"]

# def generate_questions(skills, interest):
#     prompt = f"""
# You are an AI technical interviewer.

# Ask exactly 2 clear technical interview questions.
# Do NOT explain anything.
# Do NOT add introduction.

# Skills: {skills}
# Interest: {interest}

# Format:
# 1. Question
# 2. Question
# """
#     text = ask_ollama(prompt)

#     questions = [q for q in text.split("\n") if q.strip().startswith(("1", "2"))]
#     return questions[:2]

import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:1b"

# 🔹 Base Ollama call
# def ask_ollama(prompt):
#     response = requests.post(
#         OLLAMA_URL,
#         json={
#             "model": MODEL,
#             "prompt": prompt,
#             "stream": False
#         }
#     )
# def ask_ollama(prompt):
#     import subprocess
#     result = subprocess.run(
#         ["ollama", "run", "llama3", prompt],
#         capture_output=True,
#         text=True
#     )
#     return result.stdout

import subprocess

def ask_ollama(prompt):
    result = subprocess.run(
        ["ollama", "run", "llama3", prompt],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        encoding="utf-8",
        errors="ignore"
    )
    return result.stdout.strip()

    if response.status_code == 200:
        return response.json()["response"]
    else:
        return "ERROR: Ollama not responding"

# 🔹 Generate EXACT 2 questions based on skills & interest
# def generate_questions(skills, interest):
#     prompt = f"""
# Generate ONLY 2 technical interview questions.
# No explanation.
# No introduction.
# Just questions.

# Skills: {skills}
# Interest: {interest}

# Format:
# 1. Question one
# 2. Question two
# """

#     text = ask_ollama(prompt)

#     lines = text.split("\n")
#     questions = []

#     for line in lines:
#         if line.strip().startswith(("1", "2")):
#             questions.append(line.strip())

#     return questions[:2]
def generate_questions(skills, interest):
    prompt = f"""
    Generate 2 technical interview questions
    for a student skilled in {skills}
    and interested in {interest}.
    Only return questions, nothing else.
    """

    response = ask_ollama(prompt)

    # Split into list
    questions = response.split("\n")
    questions = [q.strip() for q in questions if q.strip()]

    return questions[:2]

# 🔹 Evaluate answer
def evaluate_answer(question, answer):
    prompt = f"""
You are an interviewer.

Question:
{question}

Student Answer:
{answer}

Reply STRICTLY in this format:
Score: X/5
Feedback: short feedback
"""
    return ask_ollama(prompt)

# 🔹 Training path
def recommend_training_path(skills, interest):
    prompt = f"""
Student Skills: {skills}
Student Interest: {interest}

Give:
1. Learning roadmap
2. Tools
3. Resources
4. Career roles
"""
    return ask_ollama(prompt)

