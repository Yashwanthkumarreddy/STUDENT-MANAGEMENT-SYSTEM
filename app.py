from flask import Flask, render_template, request, redirect
import database
import student

app = Flask(__name__)

@app.route("/")
def home():
    students = student.view_students()
    return render_template("index.html", students=students)

@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        course = request.form["course"]

        student.add_student(name, age, course)

        return redirect("/")

    return render_template("add.html")

if __name__ == "__main__":
    app.run(debug=True)