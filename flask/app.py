from flask import Flask,request, redirect,url_for,session,Response

app = Flask(__name__)
app.secret_key = "secretkey"
# @app.route("/")
# def hello():
#     return "Hello"

@app.route("/",methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username == 'admin' and password=='admin':
            session['username'] = username
            return redirect(url_for("welcome"))
        else:
            return Response("Invalid credentials <a href='{url_for('login')}'></a>",mimetype="text/plain")
    
    return '''
            <form name="login" method="POST">
            <input type="text" name="username" placeholder="Username"></br>
            <input type="password" name="password" placeholder="Password"></br>
            <button type="submit">Login</button>
            </form>
        '''

@app.route('/welcome',methods=["GET","POST"])
def welcome():
    if "username" in session:
        return f'''
            Welcome, {session["username"]}, </br>
            <a href={url_for('logout')}>Logout</a>
        '''
    


@app.route("/logout",methods=["GET","POST"])  
def logout():
    session.pop('username',None)
    return redirect (url_for('login'))