from flask_sqlalchemy import SQLAlchemy
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    fullname = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(60), nullable=False) 

with app.app_context():
    db.create_all()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/signup", methods=["POST"])
def signup():
    fullname = request.form["fullname"]
    email = request.form["email"]
    password = request.form["password"]

    new_user = User(fullname=fullname, email=email, password=password)
    db.session.add(new_user)
    db.session.commit()

    return redirect(url_for("index"))

@app.route("/login", methods=["POST"])
def login():
    email = request.form["email"]
    password = request.form["password"]

    user = User.query.filter_by(email=email).first()
    if user and user.password == password:
        return f"Welcome, {user.fullname}!"
    else:
        return "Invalid email or password. Please try again."

if __name__ == "__main__":
    app.run(debug=True)