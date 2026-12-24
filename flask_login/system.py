from flask import Flask, render_template

app = Flask(__name__)

@app.route('/age/<int:age>')
def age(age):
    age = age
    return render_template("age1.html",age=age)

app.run()