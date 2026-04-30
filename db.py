import sqlite3

# create/connect database
conn = sqlite3.connect('products.db')

cursor = conn.cursor()

# create table
cursor.execute('''
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    category TEXT,
    price INTEGER
)
''')

# insert data
cursor.execute("INSERT INTO products (name, category, price) VALUES ('Laptop', 'Electronics', 60000)")
cursor.execute("INSERT INTO products (name, category, price) VALUES ('Shoes', 'Fashion', 2000)")
cursor.execute("INSERT INTO products (name, category, price) VALUES ('Watch', 'Accessories', 1500)")

# save & close
conn.commit()
conn.close()

print("Database created successfully!")