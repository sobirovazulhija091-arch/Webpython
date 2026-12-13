from flask import Flask, render_template

app = Flask(__name__)

PROJECTS = [
    {"title": "PROJECT 1", "tools": "C", "description": "WHAT IT DOES + ONE PROBLEM YOU SOLVED."},
    {"title": "PROJECT 2", "tools": "HTML, CSS, JavaScript", "description": "WHAT IT DOES."},
]

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/about")
def about():
    return render_template("about.html")

@app.get("/projects")
def projects():
    return render_template("projects.html", projects=PROJECTS)

@app.get("/contact")
def contact():
    return render_template("contact.html")