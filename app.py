from flask import Flask, render_template

app = Flask(__name__)

PROJECTS = [
    {"title": "PROJECT1", "tools": "HTML, CSS, JavaScript and Python", "description": "Show my first page in Chrome."},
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