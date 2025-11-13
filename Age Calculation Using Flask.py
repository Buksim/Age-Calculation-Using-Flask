from flask import Flask, render_template, request
from datetime import date

App = Flask(__name__)

@App.route("/", methods=['POST' , 'GET'])

def Calculate_Age():
    age = ''
    Today = date.today()
    if request.method == 'POST' and 'born_year' in request.form:
        Born_Year = int(request.form.get('born_year'))
        Age = Today.year - Born_Year
    return render_template("Index.html", age=Age)

@App.route('/')
def index():
    return render_template('Index.html')

App.run(Host='0.0.0.0', Port=8080)