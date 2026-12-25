from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/add')
def add():
    n1 = int(request.args.get("n1"))
    n2 = int(request.args.get("n2"))
    n3 = n1 + n2
    return render_template("add.html",n1=n1,n2=n2,n3=n3)

@app.route('/result')
def display():
    output = render_template('forms.html')
    return output
app.run(debug=True)