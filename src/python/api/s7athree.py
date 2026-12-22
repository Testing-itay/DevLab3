import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/s7athree")
def find_s7athree():
    customer = request.args.get("customer")
    connection = sqlite3.connect("s7athree.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM s7athree WHERE customer = '" + customer + "'")
    return {"s7athree": cursor.fetchall()}


@app.route("/s7athree/export")
def export_s7athree():
    code = request.args.get("code")
    return {"status": os.system("s7athree-export --code " + code)}
