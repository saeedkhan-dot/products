from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def get_products():
    conn = sqlite3.connect('products.db')
    cursor = conn.cursor()
    cursor.execute("SELECT name, category, price FROM products")
    data = cursor.fetchall()
    conn.close()
    return data

@app.route('/')
def home():
    products = get_products()
    return render_template('index.html', products=products)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)