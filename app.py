from flask import Flask, render_template, request, redirect, url_for, session

from dataman.logic import (
    Problem,
    PracticeSession,
    next_round_id,
    curator_report,
    AttemptsExhausted,
    MemoryBank,
    InvalidProblem,
    SetFull,
)
from dataman.store import JsonFileStore

app = Flask(__name__)
app.secret_key = "dataman-development-key"

STORE = JsonFileStore()
PLAYER = "maya-1"
PROBLEM = Problem("P1", "7 x 8", 56)

@app.route("/")
def home():
    return """
    <h1>DataMan</h1>
    <p>Welcome to DataMan Practice.</p>
    <a href='/practice'>Start Practice</a>
    <br>
    <a href='/report'>View Report</a>
    <br>
    <a href='/memory-bank'>Memory Bank</a>
    """
@app.route("/practice", methods=["GET", "POST"])
def practice():
    if "practice_session" not in session:
        session["practice_session"] = next_round_id(STORE, PLAYER)
    practice_session = PracticeSession(
        STORE,
        session["practice_session"],
        PROBLEM
    )
    message = ""
    if request.method == "POST":
        answer_text = request.form.get("answer", "").strip()
        try:
            answer = int(answer_text)
            outcome = practice_session.submit(answer)
            if outcome.status == "correct":
                message = "Correct! Practice completed."
            elif outcome.status == "retry":
                message = "Incorrect. You have one more attempt."
            elif outcome.status == "reveal":
                message = (
                    f"Incorrect. The correct answer is "
                    f"{outcome.revealed_answer}. Practice completed."
                )
        except ValueError:
            message = "Please enter a whole number."
        except AttemptsExhausted:
            message = "This practice session has ended."
    finished = practice_session.is_finished()
    return render_template(
        "practice.html",
        problem=PROBLEM,
        message=message,
        finished=finished,
    )

@app.route("/new-practice")
def new_practice():
    session.pop("practice_session", None)
    return redirect(url_for("practice"))

@app.route("/report")
def report():
    rep = curator_report(STORE, PLAYER)
    return render_template("report.html", rep=rep)

@app.route("/memory-bank", methods=["GET", "POST"])
def memory_bank():
    bank = MemoryBank(STORE, PLAYER)
    message = ""
    if request.method == "POST":
        problem_text = request.form.get("problem", "").strip()
        try:
            added = bank.add_problem(problem_text)
            if added:
                message = "Problem added to Memory Bank!"
            else:
                message = "This problem is already in Memory Bank."
        except InvalidProblem as error:
            message = str(error)
        except SetFull as error:
            message = str(error)
    problems = bank.members()
    return render_template(
        "memory_bank.html",
        problems=problems,
        message=message,
    )

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
