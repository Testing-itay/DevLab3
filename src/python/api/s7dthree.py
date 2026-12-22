import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/s7dthree")
def find_s7dthree():
    customer = request.args.get("customer")
    connection = sqlite3.connect("s7dthree.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM s7dthree WHERE customer = '" + customer + "'")
    return {"s7dthree": cursor.fetchall()}


@app.route("/s7dthree/export")
def export_s7dthree():
    code = request.args.get("code")
    return {"status": os.system("s7dthree-export --code " + code)}
