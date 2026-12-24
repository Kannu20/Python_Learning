from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def loops():
    bike = ["Hero","BMW","OD","Range rover","H2R"]
    return render_template("loops.html",bike=bike)

app.run()