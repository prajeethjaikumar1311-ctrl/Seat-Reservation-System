
from flask import Flask, render_template, redirect
import json

app = Flask(__name__)

def load_seats():
    with open("seats.json", "r") as f:
        return json.load(f)

def save_seats(seats):
    with open("seats.json", "w") as f:
        json.dump(seats, f)

@app.route("/")
def index():
    seats = load_seats()
    return render_template("index.html", seats=seats)

@app.route("/book/<seat>")
def book(seat):
    seats = load_seats()
    if seats[seat] == "available":
        seats[seat] = "booked"
    save_seats(seats)
    return redirect("/")

@app.route("/cancel/<seat>")
def cancel(seat):
    seats = load_seats()
    if seats[seat] == "booked":
        seats[seat] = "available"
    save_seats(seats)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
