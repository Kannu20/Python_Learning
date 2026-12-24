from flask  import Flask

app = Flask(__name__)

@app.route('/')
def display():
    result = """<body bgcolor = yellow>
    <h1>This is my html page</h1>
    <p>We are learning flask</p></body>"""
    
    return result

app.run()