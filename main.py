from flask import Flask, render_template
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__, template_folder='static/templates')

app.secret_key = os.environ.get("G_Maps_API")

@app.route("/api/health")
def health():
    return {"status": "ok"}, 200

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/contact_us")
def contact_us():
    return render_template("contact.html")

@app.route("/menu")
def menu():
    return render_template("menu.html")

@app.route("/reservations")
def reservations():
    return render_template("Reservations.html")

if __name__ == "__main__":
    app.run(debug=True, port=5001)