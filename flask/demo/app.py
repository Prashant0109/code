from flask import Flask,render_template
from jinja2 import Template

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "Hello world"

@app.route("/home")
def home():
    data = {
        'name':"John doe",
        'description':"Description",
    }
     
    return render_template("first_page.html", **data)

@app.route("/second")
def second():
    return render_template("second_page.html")