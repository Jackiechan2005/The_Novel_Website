from flask import Flask, render_template
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__, template_folder='static/templates')
app.recret_key = os.environ["G_Maps_API"]

@app.route("/api/health")
def health():
    return {"status": "ok"}, 200

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True, port=5001)