from flask import Flask, render_template

app = Flask(__name__)

@app.route('/temp')
def temp():
    return render_template("index.html")

app.run()