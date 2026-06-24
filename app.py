from flask import Flask
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

@app.route("/")
def home():
    return f"""
    <h1>{os.getenv('APP_NAME')}</h1>
    <h3>Environment : {os.getenv('SITE_ENV')}</h3>
    <h2>🚀 CI/CD Test Successful</h2>
    <p>Updated on 25 June 2026!!!!!!</p>
    """

@app.route("/health")
def health():
    return {
        "status": "ok"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)