# from ai_engine import chat_with_ai

# def analyze_student(name, year, skills):
#     prompt = f"Student {name}, year {year}, skills {skills}. Suggest career."
#     return chat_with_ai(prompt)

# def generate_interview_question(skill):
#     return f"What is {skill}? Explain with example."

# def evaluate_interview(answer):
#     if len(answer) > 30:
#         return "Good answer. Clear understanding."
#     else:
#         return "Answer too short. Add more explanation."

# def recommend_training_path(skills):
#     return f"Based on {skills}, focus on projects and mock interviews."

def analyze_student(year, skills, interest, cgpa):
    result = {}

    if "python" in skills.lower() and cgpa >= 7:
        result["career"] = "Software Developer"
    elif "design" in skills.lower():
        result["career"] = "UI/UX Designer"
    else:
        result["career"] = "General IT Role"

    result["suggestion"] = f"Focus more on {interest}"
    return result
# -------- TEMP / DUMMY FUNCTIONS (NO AI, NO PAISA) --------

def generate_interview_question(skill):
    return f"What is {skill}? Explain with example."

def evaluate_interview(answer):
    return "Good attempt. Needs more clarity."

def recommend_training_path(skill):
    return f"Practice advanced concepts of {skill}"

# from ollama_ai import ask_ollama

def generate_skill_based_question(skills, interest):
    prompt = f"""
    You are an interview panel.
    Generate ONE technical interview question
    based on these skills: {skills}
    and interest area: {interest}.
    """
    # return ask_ollama(prompt)