import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/s7bthree")
def find_s7bthree():
    customer = request.args.get("customer")
    connection = sqlite3.connect("s7bthree.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM s7bthree WHERE customer = '" + customer + "'")
    return {"s7bthree": cursor.fetchall()}


@app.route("/s7bthree/export")
def export_s7bthree():
    code = request.args.get("code")
    return {"status": os.system("s7bthree-export --code " + code)}
