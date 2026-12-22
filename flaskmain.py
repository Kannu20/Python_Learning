from flask import Flask

app = Flask(__name__)

@app.route('/')
def my_app():
    
    return "Hello World"

@app.route('/subject')
def subject():
    output = """<h1>Python</h1>
    <h2>C++</h1>
    """
    return output

@app.route('/name')
def name():
    output = "kanishak"
    return output

app.run()