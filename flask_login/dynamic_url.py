from flask import Flask

app = Flask(__name__)

@app.route('/add/<n1>/<n2>')
def add(n1, n2):
    a = int(n1) + int(n2)
    return str(a)

app.run()