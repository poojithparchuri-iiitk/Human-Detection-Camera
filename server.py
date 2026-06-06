from flask import Flask, request
import os
from datetime import datetime

app = Flask(__name__)

os.makedirs("images", exist_ok=True)

@app.route("/")
def home():
    return "Server Running"

@app.route("/upload", methods=["POST"])
def upload():
    image = request.data

    filename = datetime.now().strftime("%Y%m%d_%H%M%S.jpg")
    filepath = os.path.join("images", filename)

    with open(filepath, "wb") as f:
        f.write(image)

    print("Saved:", filepath)

    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)