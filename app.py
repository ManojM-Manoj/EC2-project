from flask import Flask, render_template, request
from business import generate_greeting

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        greeting_message = generate_greeting(name)
        return render_template("greetings.html", greeting=greeting_message)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
