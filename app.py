from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create Database
def init_db():
    conn = sqlite3.connect('orders.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS orders
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                 customer_name TEXT,
                 mobile TEXT,
                 address TEXT,
                 item TEXT,
                 total_amount TEXT,
                 status TEXT)''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    search = request.args.get('search', '')
    conn = sqlite3.connect('orders.db')
    c = conn.cursor()
    if search:
        c.execute("SELECT * FROM orders WHERE customer_name LIKE ? OR mobile LIKE ?",
                  ('%' + search + '%', '%' + search + '%'))
    else:
        c.execute("SELECT * FROM orders ORDER BY id DESC")
    orders = c.fetchall()
    conn.close()
    return render_template('index.html', orders=orders)

@app.route('/add', methods=['POST'])
def add():
    data = request.form
    conn = sqlite3.connect('orders.db')
    c = conn.cursor()
    c.execute("INSERT INTO orders (customer_name, mobile, address, item, total_amount, status) VALUES (?, ?, ?, ?, ?, ?)",
              (data['customer_name'], data['mobile'], data['address'],
               data['item'], data['total_amount'], "Pack"))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/update/<int:id>/<status>')
def update(id, status):
    conn = sqlite3.connect('orders.db')
    c = conn.cursor()
    c.execute("UPDATE orders SET status=? WHERE id=?", (status, id))
    conn.commit()
    conn.close()
    return redirect('/')

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)