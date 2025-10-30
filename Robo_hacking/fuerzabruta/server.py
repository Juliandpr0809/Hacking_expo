from flask import Flask, request, render_template, jsonify
from datetime import datetime

app = Flask(__name__)

VALID_USER = "admin"
VALID_PASS = "secure123"

@app.route("/")
def index():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    
    is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest' or request.accept_mimetypes.accept_json
    
    if username == VALID_USER and password == VALID_PASS:
        if is_ajax or request.headers.get('Accept') == 'application/json':
            return jsonify({"ok": True})
        else:
            return jsonify({"ok": True})
    
    if is_ajax or request.headers.get('Accept') == 'application/json':
        return ("Unauthorized", 401)
    return ("Unauthorized", 401)

@app.route("/success")
def success():
    username = request.args.get("username", "Usuario")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ip = request.remote_addr
    return render_template("success.html", username=username, timestamp=timestamp, ip=ip)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)
