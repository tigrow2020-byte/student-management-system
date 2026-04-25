from flask import Flask, request, redirect
from database import init_db, add_student, get_students, delete_student

app = Flask(__name__)
init_db()

@app.route("/")
def home():
    students = get_students()
    html = "<h1>Student Management System</h1>"
    html += "<form method='POST' action='/add'>"
    html += "Name: <input name='name'><br>"
    html += "Age: <input name='age'><br>"
    html += "Marks: <input name='marks'><br>"
    html += "<button type='submit'>Add Student</button>"
    html += "</form><br>"
    html += "<h2>All Students:</h2>"
    for s in students:
        html += f"{s[1]} | Age:{s[2]} | Marks:{s[3]} "
        html += f"<a href='/delete/{s[0]}'>❌ Delete</a><br>"
    return html

@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    age = request.form["age"]
    marks = request.form["marks"]
    add_student(name, age, marks)
    return redirect("/")

@app.route("/delete/<int:id>")
def delete(id):
    delete_student(id)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
