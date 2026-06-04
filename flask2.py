from flask import Flask, render_template, request, redirect
from datetime import datetime
import json
import os

app = Flask(__name__)

def load_todos():
    if os.path.exists("todos.json"):
        with open("todos.json", "r") as f:
            return json.load(f)
    return []

def save_todos(todos):
    with open("todos.json", "w") as f:
        json.dump(todos, f)

@app.route("/")
def index():
    todos = load_todos()
    return render_template("ghq.html", todos=todos)
    
@app.route("/edit/<int:index>", methods=["POST"])
def edit(index):
    todos = load_todos()
    todos[index]["text"] = request.form["text"]
    save_todos(todos)
    return redirect("/")

@app.route("/add", methods=["POST"])
def add():
    todos = load_todos()
    todo = request.form["todo"]
    now = datetime.now().strftime("%H:%M")
    todos.append({"text": todo, "time": now})
    save_todos(todos)
    return redirect("/")

@app.route("/delete/<int:index>", methods=["POST"])
def delete(index):
    todos = load_todos()
    todos.pop(index)
    save_todos(todos)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)