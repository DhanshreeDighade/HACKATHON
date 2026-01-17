
# import os
# from openai import OpenAI

# client = OpenAI()   # <-- yahin key automatically uth jaayegi

# def chat_with_ai(user_message):
#     response = client.responses.create(
#         model="gpt-5-mini",
#         input=user_message
#     )
#     return response.output_text

def chat_with_ai(user_message):
    user_message = user_message.lower()

    if "python" in user_message:
        return "Python roadmap: Basics → DSA → Flask/Django → Projects."
    elif "web" in user_message:
        return "Web dev path: HTML, CSS, JS, React, Backend."
    elif "ai" in user_message or "ml" in user_message:
        return "AI path: Python → Math → ML basics → Mini projects."
    elif "interview" in user_message:
        return "Prepare DSA, projects explanation, and mock interviews."
    else:
        return "Focus on skill-building, consistency, and real projects."