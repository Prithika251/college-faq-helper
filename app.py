from flask import Flask, jsonify, render_template, request, session

from service import answer_question

app = Flask(__name__)
app.secret_key = "college-faq-local-secret"


@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    result = None
    history = session.get("history", [])

    if request.method == "POST":
        question = request.form.get("question", "")
        result = answer_question(question)

        if result["ok"] and question.strip():
            history.append({
                "question": question,
                "answer": result["answer"],
                "source": result["source"]
            })
            session["history"] = history[-30:]

    return render_template(
        "index.html",
        question=question,
        result=result,
        history=session.get("history", [])
    )


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(debug=True)
