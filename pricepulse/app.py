from flask import Flask, request, redirect, render_template_string
import sqlite3
from pathlib import Path
app=Flask(__name__); DB=Path(__file__).with_name("prices.db")
def connect():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row
    c.execute("CREATE TABLE IF NOT EXISTS observations(id INTEGER PRIMARY KEY, product TEXT NOT NULL, store TEXT NOT NULL, price REAL NOT NULL, observed_at TEXT DEFAULT CURRENT_TIMESTAMP)")
    return c
PAGE='''<!doctype html><title>PricePulse</title><h1>PricePulse</h1><p>Manual product price journal</p><form method="post"><input name="product" placeholder="Product" required><input name="store" placeholder="Store" required><input name="price" type="number" step=".01" min="0" placeholder="Price" required><button>Add observation</button></form><h2>Recent observations</h2><table border="1" cellpadding="7"><tr><th>Product</th><th>Store</th><th>Price</th><th>Observed</th></tr>{% for r in rows %}<tr><td>{{r.product}}</td><td>{{r.store}}</td><td>{{'%.2f'|format(r.price)}}</td><td>{{r.observed_at}}</td></tr>{% endfor %}</table>'''
@app.route("/",methods=["GET","POST"])
def home():
    with connect() as c:
        if request.method=="POST":
            try: price=float(request.form["price"])
            except ValueError: return "Invalid price",400
            if price<0:return "Price must be non-negative",400
            c.execute("INSERT INTO observations(product,store,price) VALUES(?,?,?)",(request.form["product"].strip(),request.form["store"].strip(),price));return redirect("/")
        rows=c.execute("SELECT * FROM observations ORDER BY id DESC LIMIT 100").fetchall()
    return render_template_string(PAGE,rows=rows)
if __name__=="__main__": app.run(debug=True)
