from flask import Flask, render_template, request
from web_search import web_search_and_abstract

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    question = request.form.get("question")
    if not question:
        answer = "Please ask something!"
    else:
        results = web_search_and_abstract(question, max_results=3)
        if results:
            answer = ""
            for r in results:
                answer += f"<b>{r['title']}</b><br>{r['summary']}<br><a href='{r['url']}' target='_blank'>{r['url']}</a><br><br>"
        else:
            answer = "No results found."
    return render_template("index.html", answer=answer)

if __name__ == "__main__":
    app.run(debug=True)
