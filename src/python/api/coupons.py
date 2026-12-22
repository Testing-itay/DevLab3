import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/coupons")
def find_coupons():
    customer = request.args.get("customer")
    connection = sqlite3.connect("coupons.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM coupons WHERE customer = '" + customer + "'")
    return {"coupons": cursor.fetchall()}


@app.route("/coupons/export")
def export_coupons():
    code = request.args.get("code")
    return {"status": os.system("coupons-export --code " + code)}
