from flask import Flask

app = Flask(__name__)


@app.route("/")
def chat():
    total = 0
    for i in range(2_000_000):
        total += i % 7
    return (
        "(auto deployed) Hello! I'm the mini chatbot for the Cloud "
        "Infrastructure Management class. How can I help you?"
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
