import mimetypes

from flask import Flask, request, render_template, flash, redirect, abort, jsonify, Response
import json
import sqlite3
from contextlib import closing

def db_connection():
    conn = None
    try:
        conn = sqlite3.connect("card.sqlite")
    except sqlite3.error as e:
        print(e)
    return conn


app = Flask(__name__)
@app.route('/')
def homepage():
    return render_template('home.html')

@app.route('/seller')
def seller():
    return render_template('seller.html')
@app.route('/buyer')
def buyer():
    with closing(db_connection()) as conn:
        conn.row_factory = sqlite3.Row
        cards = conn.execute("SELECT id, name, condition, price FROM cards").fetchall()

    return render_template('buyer.html', cards=cards)

@app.route('/listcard',methods=["GET","POST"])
def listcard():
    if request.method == "GET":
        return render_template("list_card.html")
    name = request.form.get("card_name")
    condition = request.form.get("card_condition")
    price = request.form.get("card_price")
    image = request.files["card_image"]
    image_bytes = image.read()

    conn = db_connection()
    cursor = conn.cursor()
    cursor.execute("""INSERT INTO cards (name, condition, price, filename, mimetype,
    data) VALUES (?, ?, ?, ?, ?, ?)""",(name,condition,price,image.filename,image.mimetype,image_bytes)
                   )
    conn.commit()
    conn.close()
    return render_template('list_card.html')


@app.route('/image/<int:card_id>')
def upload_image(card_id):
    with closing(db_connection()) as conn:
        row = conn.execute(
            "SELECT data, mimetype FROM cards WHERE id = ?",
            (card_id,),
        ).fetchone()

    if row is None or row[0] is None:
        abort(404)

    image_bytes, mime_type = row
    return Response(image_bytes, mimetype=mime_type)

if __name__ == '__main__':
    app.run(debug=True)