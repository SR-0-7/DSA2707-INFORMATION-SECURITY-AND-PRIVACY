# Experiment 28: Prevent SQL Injection with Parameterized Queries

import sqlite3

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
con.executemany("INSERT INTO users (username, password) VALUES (?, ?)",
                [("admin", "Adm!n#2024"), ("alice", "al1ce_pw")])

def login_vulnerable(user, pw):
    query = f"SELECT username FROM users WHERE username = '{user}' AND password = '{pw}'"
    return con.execute(query).fetchall(), query

def login_safe(user, pw):
    return con.execute("SELECT username FROM users WHERE username = ? AND password = ?",
                       (user, pw)).fetchall()

attacks = [("admin' --", "wrong"), ("x", "' OR '1'='1")]
for user, pw in attacks:
    rows, q = login_vulnerable(user, pw)
    print("Vulnerable query:", q)
    print("   result:", rows or "login failed")
    print("   safe version result:", login_safe(user, pw) or "login failed\n")
print("Legitimate login (safe):", login_safe("alice", "al1ce_pw"))