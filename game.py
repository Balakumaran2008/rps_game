import random
from flask import Flask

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

@app.route("/")
def home():
    outcome, machine = play("rock")
    return f"You: rock | Machine: {machine} | Result: {outcome}"

app.run(debug=True)