# from flask import Flask, render_template, request

# app = Flask(__name__)

# @app.route('/add')
# def data():
#     user = {"Raj":"Raj123", "Hitesh":"H123", "Om":"Om123"}
#     uname = request.args.get("uname")
#     password = request.args.get("password")
    
#     if uname in user and user[uname] == password:
#         return f"<h1>Hello {uname} you are logged in!</h1>"
        
#     else:
#         return "<h1>Invalid Credentials</h1>"

# @app.route('/login')
# def display():
#     return render_template('login.html')

# app.run(debug=True)

from flask import Flask, render_template, request
import mysql.connector

con = mysql.connector.connect(username = "root", password = "kannu@123", database = "signup")

cur = con.cursor()
app = Flask(__name__)

@app.route('/add')
def data():
    uname = request.args.get("uname")
    password = request.args.get("password")
    query = "select * from added where username = %s AND password = %s"
    cur.execute(query, (uname, password))
    result = cur.fetchone()
    if result:
        output = f'<h1>The {uname} is successfully login</h1>'
        return output
    else:
        output = f'<h1>The {uname} is invalid credentails</h1>'
        return output
    
    # if uname in user and user[uname] == password:
    #     return f"<h1>Hello {uname} you are logged in!</h1>"
        
    # else:
    #     return "<h1>Invalid Credentials</h1>"

@app.route('/login')
def display():
    return render_template('login.html')

app.run(debug=True)