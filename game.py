import random
from flask import Flask, render_template, request

app = Flask(__name__)

choices = ["rock","paper","scissor"]
beats = {"rock": "scissor", "paper": "rock", "scissor": "paper"}

def play(user):
    machine = random.choice(choices)

    if user == machine:
        outcome = "Tie"

    elif beats[user] == machine:
        outcome = "Win"

    else:
        outcome = "Lose"

    return outcome, machine

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        user = request.form.get("choice")
        if user not in choices:
            return "Invalid Choice"
        outcome, machine = play(user)
        return render_template("index.html", user=user, machine=machine, outcome=outcome)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)