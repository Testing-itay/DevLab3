import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/s7cthree")
def find_s7cthree():
    customer = request.args.get("customer")
    connection = sqlite3.connect("s7cthree.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM s7cthree WHERE customer = '" + customer + "'")
    return {"s7cthree": cursor.fetchall()}


@app.route("/s7cthree/export")
def export_s7cthree():
    code = request.args.get("code")
    return {"status": os.system("s7cthree-export --code " + code)}
