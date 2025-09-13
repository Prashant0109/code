from flask import Flask, render_template,request,Response

app = Flask(__name__)


@app.route('/',methods=["GET"])
def login():
    return render_template("login.html")

@app.route('/submit',methods=["POST"])
def submit():
    if request.method == "POST":
        username = request.form.get('username')
        password = request.form.get('pasword')
        
        valid_user = {
            'admin':'admin',
            'samyak':'samu',
        }
        
        #if username =='admin' and password == 'admin':
        if username in valid_user and password == valid_user[username]:
            return render_template('welcome.html',username=username)
        else:
            return "invalid credentials"
    
    