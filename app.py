from flask import Flask, render_template, request, redirect
import sqlite3
from ai_engine import generate_timetable

app = Flask(__name__)

# Database init
def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            strength TEXT,
            total_topics INTEGER,
            completed_topics INTEGER,
            remaining_topics INTEGER
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        exam_date = request.form["exam_date"]
        return redirect(f"/subjects?exam_date={exam_date}")
    return render_template("index.html")

@app.route("/subjects", methods=["GET", "POST"])
def subjects():
    exam_date = request.args.get("exam_date")

    if request.method == "POST":
        name = request.form["name"]
        strength = request.form["strength"]
        total = int(request.form["total"])
        completed = int(request.form["completed"])
        remaining = total - completed

        conn = sqlite3.connect("database.db")
        c = conn.cursor()
        c.execute(
            "INSERT INTO subjects (name, strength, total_topics, completed_topics, remaining_topics) VALUES (?, ?, ?, ?, ?)",
            (name, strength, total, completed, remaining),
        )
        conn.commit()
        conn.close()

    return render_template("subject_form.html", exam_date=exam_date)

@app.route("/timetable")
def timetable():
    exam_date = request.args.get("exam_date")

    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("SELECT name, strength, remaining_topics FROM subjects")
    subjects = c.fetchall()
    conn.close()

    plan = generate_timetable(subjects, exam_date)

    return render_template("timetable.html", plan=plan)


if __name__ == "__main__":
    app.run(debug=True)
