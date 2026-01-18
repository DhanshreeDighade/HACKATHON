


# print("🔥 THIS APP.PY IS RUNNING 🔥")

# # from flask import Flask, render_template, request
# # import requests

# # app = Flask(__name__)
# # app.secret_key = "supersecretkey"
# from flask import Flask, render_template, request, session, redirect, jsonify
# from ollama_ai import ask_ollama
# from ollama_ai import (
#     generate_questions,
#     evaluate_answer,
#     recommend_training_path
# )

# app = Flask(__name__)
# app.secret_key = "supersecretkey"   # 🔐 REQUIREDfrom flask import Flask, render_template, request, session, redirect, jsonify
# from ollama_ai import (
#     generate_questions,
#     evaluate_answer,
#     recommend_training_path
# )

# app = Flask(__name__)
# app.secret_key = "supersecretkey"   # 🔐 REQUIRED
# from flask import session


# from flask import Flask, render_template, request, jsonify
# from ai_engine import chat_with_ai
# # from ollama_ai import generate_skill_based_question
# from mock_interview import get_mock_questions, evaluate_answers
# # from ollama_ai import generate_question, evaluate_answer

# from industry_data import(


# analyze_student,
# generate_interview_question,
# evaluate_interview,
# recommend_training_path

# )
# app = Flask(__name__)
# app.secret_key = "ai_interview_secret"
# # ---------------- TEST ROUTE ----------------
# @app.route("/test")
# def test():
#     return "Flask is working perfectly"


# # ---------------- HOME ----------------
# @app.route("/")
# def index():
#     return render_template("index.html")

# # ✅ YAHI PE DAALNA HAI (dashboard route)
# @app.route("/dashboard")
# def dashboard():
#     return render_template("dashboard.html")


# # ---------------- STUDENT REGISTRATION ----------------
# @app.route("/student", methods=["GET", "POST"])
# def student():
#     if request.method == "POST":
#         name = request.form.get("name")
#         year = request.form.get("year")
#         skills = request.form.get("skills")
#         interest = request.form.get("interest")

#         try:
#             cgpa = float(request.form.get("cgpa", 0))
#         except ValueError:
#             cgpa = 0.0

#         ai_result = analyze_student(year, skills, interest, cgpa)

#         if year in ["1st", "2nd", "3rd"]:
#             return render_template(
#                 "training.html",
#                 name=name,
#                 year=year,
#                 interest=interest,
#                 ai_result=ai_result
#             )
#         else:
#             return render_template(
#                 "placement.html",
#                 name=name,
#                 year=year,
#                 interest=interest,
#                 ai_result=ai_result
#             )

#     return render_template("student.html")


# # ---------------- AI CHAT ----------------
# @app.route("/ai-chat", methods=["POST"])
# def ai_chat():
#     msg = request.form.get("message")

#     if not msg:
#         return jsonify({"reply": "Please ask a question."})

#     reply = chat_with_ai(msg)
#     return jsonify({"reply": reply})



# @app.route("/ai-interview")
# def ai_interview():

#     skills = session.get("skills")
#     interest = session.get("interest")

#     if not skills or not interest:
#         return "Skills & Interest missing"

#     # First time only
#     if "questions" not in session:
#         session["questions"] = generate_questions(skills, interest)
#         session["current_q"] = 0
#         session["score"] = 0

#     q_no = session["current_q"]
#     question = session["questions"][q_no]

#     return render_template(
#         "ai_interview.html",
#         question=question,
#         q_no=q_no + 1,
#         total=2
#     )


# @app.route("/submit-interview", methods=["POST"])
# def submit_interview():

#     answer = request.form.get("answer")
#     q_no = session["current_q"]
#     question = session["questions"][q_no]

#     evaluation = evaluate_answer(question, answer)

#     score = 0
#     if "Score:" in evaluation:
#         try:
#             score = int(evaluation.split("Score:")[1].split("/")[0].strip())
#         except:
#             score = 0

#     session["score"] += score
#     session["current_q"] += 1

#     # Interview finished
#     if session["current_q"] >= 2:
#         final_score = session["score"]
#         session.clear()
#         return render_template(
#             "interview_result.html",
#             final_score=final_score,
#             evaluation=evaluation
#         )

#     return redirect("/ai-interview")





# @app.route("/training-path", methods=["GET", "POST"])
# def training_path():

#     if request.method == "POST":
#         skills = request.form.get("skills")
#         interest = request.form.get("interest")

#     else:  # GET request (browser direct open)
#         skills = request.args.get("skills")
#         interest = request.args.get("interest")

#     if not skills:
#         skills = "Android Development"
#     if not interest:
#         interest = "Mobile App Development"

#     ai_result = recommend_training_path(skills, interest)

#     return render_template(
#         "training_path.html",
#         skills=skills,
#         interest=interest,
#         ai_result=ai_result
#     )



# @app.route("/start-interview")
# def start_interview():
#     reply =ask_ollama(
#         "You are an interviewer. Ask first technical interview question based on programming skills."
#     )
#     return {"question": reply}


# @app.route("/ask-ai", methods=["POST"])
# def ask_ai():
#     data = request.json
#     reply = ask_ollama(data["message"])
#     return {"reply": reply}


# # ---------------- RUN ----------------
# if __name__ == "__main__":
#     app.run(debug=True)

    

print("🔥 THIS APP.PY IS RUNNING 🔥")

from flask import (
    Flask,
    render_template,
    request,
    session,
    redirect,
    jsonify
)
from ollama_ai import ask_ollama

# ================= AI IMPORTS =================
# from ollama_ai import (
#     ask_ollama,
#     generate_questions,
#     evaluate_answer,
#     recommend_training_path
# )

# from ai_engine import chat_with_ai
from ai_engine import (
    chat_with_ai,
    generate_questions,
    evaluate_answer,
    recommend_training_path
)


from industry_data import analyze_student

# ================= APP CONFIG =================
app = Flask(__name__)
app.secret_key = "supersecretkey"   # REQUIRED for session

# ================= TEST =================
@app.route("/test")
def test():
    return "Flask is working perfectly"

# ================= HOME =================
@app.route("/")
def index():
    return render_template("index.html")

# ================= DASHBOARD =================
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

# ================= STUDENT FORM =================
@app.route("/student", methods=["GET", "POST"])
def student():
    if request.method == "POST":
        name = request.form.get("name")
        year = request.form.get("year")
        skills = request.form.get("skills")
        interest = request.form.get("interest")
        cgpa = request.form.get("cgpa", 0)

        # save for interview
        session["skills"] = skills
        session["interest"] = interest

        ai_result = analyze_student(year, skills, interest, cgpa)

        if year in ["1st", "2nd", "3rd"]:
            return render_template(
                "training.html",
                name=name,
                year=year,
                skills=skills,
                interest=interest,
                ai_result=ai_result
            )
        else:
            return render_template(
                "placement.html",
                name=name,
                year=year,
                skills=skills,
                interest=interest,
                ai_result=ai_result
            )

    return render_template("student.html")

# ================= AI CHAT =================
@app.route("/ai-chat", methods=["POST"])
def ai_chat():
    msg = request.form.get("message")

    if not msg:
        return jsonify({"reply": "Please type a message"})

    reply = chat_with_ai(msg)
    return jsonify({"reply": reply})

# ================= AI INTERVIEW =================
# @app.route("/ai-interview")
# def ai_interview():
#     skills = request.args.get("skills")
#     interest = request.args.get("interest")

#     if not skills or not interest:
#         return "Skills & Interest missing"

#     # Initialize interview
#     if "questions" not in session:
#         session["questions"] = generate_questions(skills, interest)
#         session["current_q"] = 0
#         session["score"] = 0

#     q_no = session["current_q"]
#     question = session["questions"][q_no]

#     return render_template(
#         "ai_interview.html",
#         question=question,
#         q_no=q_no + 1,
#         total=len(session["questions"])
#     )

@app.route("/ai-interview")
def ai_interview():
    skills = request.args.get("skills")
    interest = request.args.get("interest")

    # AI prompt
    prompt = f"""
    Ask 2 technical interview questions
    based on skill: {skills}
    and interest: {interest}
    """

    ai_response = ask_ollama(prompt)

    # Questions ko list me convert karo
    questions = ai_response.strip().split("\n")

    return render_template(
        "ai_interview.html",
        skills=skills,
        interest=interest,
        questions=questions
    )
@app.route("/prepare-interview")
def prepare_interview():
    skills = session.get("skills")
    interest = session.get("interest")

    # 🔥 QUESTIONS GENERATED ONCE
    questions = generate_questions(skills, interest)

    session["questions"] = questions
    session["current_q"] = 0
    session["score"] = 0

    return redirect("/ai-interview")

@app.route("/generate-question")
def generate_question():
    questions = session.get("questions", [])
    q_no = session.get("current_q", 0)

    if q_no < len(questions):
        return {"question": questions[q_no]}
    else:
        return {"question": "Interview Completed"}

# @app.route("/submit-interview", methods=["POST"])
# def submit_interview():
#     answer = request.form.get("answer")

#     q_no = session["current_q"]
#     question = session["questions"][q_no]

#     questions=session.get("questions")
#     if not questions:
#         return redirect("/student")
#     question=questions[q_no]


#     evaluation = evaluate_answer(question, answer)

#     score = 0
#     if "Score:" in evaluation:
#         try:
#             score = int(evaluation.split("Score:")[1].split("/")[0].strip())
#         except:
#             score = 0

#     session["score"] += score
#     session["current_q"] += 1

#     # Interview finished
#     if session["current_q"] >= 2:
#         final_score = session["score"]
#         session.clear()
#         return render_template(
#             "interview_result.html",
#             final_score=final_score,
#             evaluation=evaluation
#         )

#     return redirect("/ai-interview")

@app.route("/submit-interview", methods=["POST"])
def submit_interview():
    questions = session.get("questions")
    q_no = session.get("current_q", 0)

    if not questions:
        return redirect("/student")

    if q_no >= len(questions):
        return redirect("/interview-result")

    answer = request.form.get("answer")
    question = questions[q_no]

    session["current_q"] = q_no + 1

    return redirect("/ai-interview")



# ================= TRAINING PATH =================
@app.route("/training-path", methods=["GET", "POST"])
def training_path():
    if request.method == "POST":
        skills = request.form.get("skills")
        interest = request.form.get("interest")
    else:
        skills = request.args.get("skills")
        interest = request.args.get("interest")

    if not skills:
        skills = "Python"
    if not interest:
        interest = "Software Development"

    ai_result = recommend_training_path(skills, interest)

    return render_template(
        "training_path.html",
        skills=skills,
        interest=interest,
        ai_result=ai_result
    )

# ================= QUICK INTERVIEW API =================
@app.route("/start-interview")
def start_interview():
    reply = ask_ollama(
        "Ask one technical interview question for a computer science student."
    )
    return jsonify({"question": reply})

# ================= ASK AI (CHAT) =================
@app.route("/ask-ai", methods=["POST"])
def ask_ai():
    data = request.json
    reply = ask_ollama(data["message"])
    return jsonify({"reply": reply})

# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)
