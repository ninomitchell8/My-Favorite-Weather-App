from flask import Flask, request, jsonify
import sqlite3
import requests
from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, get_weather

app = Flask(__name__)

app = Flask(__name__, template_folder='templates')

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
app.config["TEMPLATES_AUTO_RELOAD"] = True

Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///weather.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response

@app.route("/", methods=["GET"])
@login_required
def index():

    user_id = session["user_id"]

    users = db.execute(

        "SELECT * FROM users WHERE id = ?",user_id
    )

    for row in users :

        cityOne = row ["city1"]
        cityTwo = row ["city2"]

        city1 = get_weather(cityOne)
        city2 = get_weather(cityTwo)

        if not city1:
            return apology (f" Could not get weather for Most favorite city. Check city name!",400)

        if not city2:
            return apology (f" Could not get weather for Most favorite city. Check city name!",400)

        city1Temp = round(city1["temp"])
        city1Description = city1["description"]

        city2Temp = round(city2["temp"])
        city2Description = city2["description"]

        delta = 0

        if city1Temp > city2Temp :
            delta = city1Temp - city2Temp

        elif city1Temp < city2Temp :
            delta = city2Temp - city1Temp

    return render_template ("index.html",city1Temp = city1Temp,city1Description = city1Description ,city2Temp = city2Temp,city2Description = city2Description, users = users, delta = delta, cityOne =cityOne, cityTwo = cityTwo)


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""

    # Forget user ID

    session.clear()

    userNameCheck = ""

    if request.method == "POST":

        # ensure username & password was submitted

        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")
        city1 = request.form.get("city1")
        city2 = request.form.get("city2")
        checkCity1 = str(get_weather(city1))
        checkCity2 = str(get_weather(city2))


        if not username :
            return apology("must create username!", 400)

        if not password:
            return apology("must create password", 400)

        # Ensure confirmed password and password match
        if not password == confirmation:

            return apology("Passwords Dont match!!!", 400)

        if city1 == city2:
            return apology("Favorite city and Second Favorite city cannot be the same!!!",400)

        if not checkCity1 :
            return apology(f"{city1} is not a valid city. Please check your spelling.", 400)
      

        if not checkCity2 :
            return apology(f"{city2} is not a valid city. Please check your spelling.", 400)

        userNameChck = db.execute(
            "SELECT * FROM users WHERE username = ?", username
        )

        for row in userNameChck:

            userNameCheck = row["username"]

        # See that created username dont exist in db
        if (username == userNameCheck):

            return apology("Username already exist",400)

        else:
            # hash passwword

            hash =  generate_password_hash (password)


            db.execute(

                "INSERT INTO users (username,hash,city1,city2) VALUES (?,?,?,?)", username,hash,city1.upper(),city2.upper()
            )

        return render_template("login.html")

    if request.method == "GET":

        return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    username = request.form.get("username")

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 400)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 400)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?",username
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):

            return apology("invalid username and/or password", 400)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")

@app.route("/logout", methods=["GET"])
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    if request.method == "GET":

        return render_template("login.html")

@app.route('/favorite', methods=['GET', 'POST'])
def favorite():
    user_id = session["user_id"]

    city1 = request.form.get("city1")
    checkCity1 = str(get_weather(city1))


    if request.method == "POST":

        if not checkCity1 :
            return apology(f"{city1} is not a valid city. Please check your spelling.", 400)

        db.execute(

            "UPDATE users SET city1 = ? WHERE id = ?",city1.capitalize(), user_id
        )

        return redirect ("/")

    if request.method == "GET":
        return render_template ("favorite.html")


@app.route('/second_favorite', methods=['GET', 'POST'])

def second_favorite():
    user_id = session["user_id"]

    city2 = request.form.get("city2")
    checkCity2 = get_weather(city2)

    if not checkCity2:
        return apology("Your Second favorite city don't exist!!!",400)


    if request.method == "POST":

        db.execute(

            "UPDATE users SET city2 = ? WHERE id = ?",city2.capitalize(), user_id
        )

        return redirect ("/")

    if request.method == "GET":
        return render_template ("second_favorite.html")

