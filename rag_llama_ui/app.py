from flask import Flask, render_template, request, jsonify
from rag import query_rag

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    question = request.json["question"]
    answer, citations = query_rag(question)

    return jsonify({
        "answer": answer,
        "citations": citations
    })


if __name__ == "__main__":
    app.run(debug=True)
