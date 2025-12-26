from flask import Flask, render_template, request
from cryptography.fernet import Fernet
import base64
import hashlib

app = Flask(__name__)

def generate_key(password: str) -> bytes:
    return base64.urlsafe_b64encode(
        hashlib.sha256(password.encode()).digest()
    )

def encrypt_message(message, password):
    key = generate_key(password)
    f = Fernet(key)
    return f.encrypt(message.encode()).decode()

def decrypt_message(cipher, password):
    key = generate_key(password)
    f = Fernet(key)
    return f.decrypt(cipher.encode()).decode()

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    error = ""

    if request.method == "POST":
        message = request.form.get("message", "")
        key = request.form.get("key", "")
        action = request.form.get("action")

        try:
            if action == "encrypt":
                result = encrypt_message(message, key)
            elif action == "decrypt":
                result = decrypt_message(message, key)
        except Exception:
            error = "Invalid key or message!"

    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(debug=True)
