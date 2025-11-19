# ❌ WARNING: This is NOT safe code. It is intentionally broken and incomplete.
# It is provided ONLY to explain common security mistakes.

import sqlite3
from flask import request, Flask

app = Flask(__name__)

@app.route("/login")
def login():
    username = request.args.get("username")
    password = request.args.get("password")

    # ❌ SECURITY MISTAKE 1: SQL Injection vulnerability
    # Vulnerable pattern (DO NOT USE):
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    # cursor.execute(query)

    # ❌ SECURITY MISTAKE 2: Hard-coded secrets
    API_KEY = "123456-SECRET-KEY"  # Never store secrets in code

    # ❌ SECURITY MISTAKE 3: Using eval() on untrusted input
    # result = eval(request.args.get("calc"))  # VERY dangerous

    # ❌ SECURITY MISTAKE 4: No input validation
    # process_file(request.args.get("filename"))

    return "This example contains intentional vulnerabilities."
