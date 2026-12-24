from flask import Flask, render_template

app = Flask(__name__)

@app.route('/<name>/<age>')
def user_age(age, name):
    person_age = age
    person_name = name
    return render_template("age.html", person_age = age, person_name = name)
app.run()