print("🔥 THIS APP.PY IS RUNNING 🔥")


from flask import session


from flask import Flask, render_template, request, jsonify
from ai_engine import chat_with_ai
# from ollama_ai import generate_skill_based_question
from mock_interview import get_mock_questions, evaluate_answers
from ollama_ai import generate_question, evaluate_answer

from industry_data import(


analyze_student,
generate_interview_question,
evaluate_interview,
recommend_training_path

)
app = Flask(__name__)
app.secret_key = "ai_interview_secret"
# ---------------- TEST ROUTE ----------------
@app.route("/test")
def test():
    return "Flask is working perfectly"


# ---------------- HOME ----------------
@app.route("/")
def index():
    return render_template("index.html")

# ✅ YAHI PE DAALNA HAI (dashboard route)
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# ---------------- STUDENT REGISTRATION ----------------
@app.route("/student", methods=["GET", "POST"])
def student():
    if request.method == "POST":
        name = request.form.get("name")
        year = request.form.get("year")
        skills = request.form.get("skills")
        interest = request.form.get("interest")

        try:
            cgpa = float(request.form.get("cgpa", 0))
        except ValueError:
            cgpa = 0.0

        ai_result = analyze_student(year, skills, interest, cgpa)

        if year in ["1st", "2nd", "3rd"]:
            return render_template(
                "training.html",
                name=name,
                year=year,
                interest=interest,
                ai_result=ai_result
            )
        else:
            return render_template(
                "placement.html",
                name=name,
                year=year,
                interest=interest,
                ai_result=ai_result
            )

    return render_template("student.html")


# ---------------- AI CHAT ----------------
@app.route("/ai-chat", methods=["POST"])
def ai_chat():
    msg = request.form.get("message")

    if not msg:
        return jsonify({"reply": "Please ask a question."})

    reply = chat_with_ai(msg)
    return jsonify({"reply": reply})


# @app.route("/ai-interview", methods=["GET"])
# def ai_interview():
#     skills = request.args.get("skills")
#     interest = request.args.get("interest")

#     question = generate_question(skills, interest)

#     return render_template(
#         "ai_interview.html",
#         question=question,
#         skills=skills,
#         interest=interest
#     )
@app.route("/ai-interview")
def ai_interview():
    skills = request.args.get("skills", "")
    interest = request.args.get("interest", "")

    # First time interview start
    session["skills"] = skills
    session["interest"] = interest
    session["current_q"] = 1
    session["score"] = 0
    session["history"] = []

    question = generate_question(skills, interest)

    session["current_question"] = question

    return render_template(
        "ai_interview.html",
        question=question,
        q_no=1,
        total=5
    )

# @app.route("/ai-interview-submit", methods=["POST"])
# def ai_interview_submit():
#     question = request.form.get("question")
#     answer = request.form.get("answer")

#     result = evaluate_answer(question, answer)

#     return render_template(
#         "interview_result.html",
#         result=result
#     )

@app.route("/submit-interview", methods=["POST"])
def submit_interview():
    answer = request.form.get("answer")
    question = session.get("current_question")

    # Evaluate using AI
    evaluation = evaluate_answer(question, answer)

    # Simple score extraction (basic)
    if "Score:" in evaluation:
        try:
            score_line = evaluation.split("Score:")[1]
            score = int(score_line.split("/")[0].strip())
        except:
            score = 0
    else:
        score = 0

    session["score"] += score
    session["history"].append({
        "question": question,
        "answer": answer,
        "evaluation": evaluation
    })

    session["current_q"] += 1

    # 🔚 If 10 questions done
    if session["current_q"] > 5:
        return render_template(
            "interview_result.html",
            final_score=session["score"],
            history=session["history"]
        )

    # 🔁 Next Question
    next_question = generate_question(
        session["skills"],
        session["interest"]
    )

    session["current_question"] = next_question

    return render_template(
        "ai_interview.html",
        question=next_question,
        q_no=session["current_q"],
        total=5
    )




# ---------------- INDUSTRY TRAINING PATH ----------------
@app.route("/training-path/<interest>")
def training_path(interest):
    modules = recommend_training_path(interest)
    return render_template(
        "training_path.html",
        interest=interest,
        modules=modules
    )
import requests

def ask_ollama(prompt):
    res = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3",
            "prompt": prompt,
            "stream": False
        }
    )
    return res.json()["response"]


@app.route("/start-interview")
def start_interview():
    reply = ask_ollama(
        "You are an interviewer. Ask first technical interview question based on programming skills."
    )
    return {"question": reply}


@app.route("/ask-ai", methods=["POST"])
def ask_ai():
    data = request.json
    reply = ask_ollama(data["message"])
    return {"reply": reply}


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)

    