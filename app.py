from flask import Flask, render_template, request
import csv
import os

app = Flask(__name__)

CSV_FILE = "members.csv"

# ensure CSV exists + header
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["first_name", "last_name", "dob", "email"])

@app.route("/", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        dob = request.form["dob"]
        email = request.form["email"]

        with open(CSV_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([first_name, last_name, dob, email])

        return "Registration successful 🎉"

    return render_template("form.html")

if __name__ == "__main__":
    app.run(debug=True)
