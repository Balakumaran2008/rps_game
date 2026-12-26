import random
from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "pabloescobar"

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

        rounds = session.get("rounds", 0)
        rounds += 1
        session["rounds"] = rounds
        wins = session.get("wins", 0)
        if outcome == "Win":
            wins += 1
        session["wins"] = wins

        return render_template("index.html", user=user, machine=machine, outcome=outcome, rounds=rounds, wins=wins)
    return render_template("index.html")

@app.route("/reset", methods=["POST"])
def reset():
    session.clear()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)