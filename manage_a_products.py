import pyodbc

connection_string = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=my_store;"
    "Trusted_Connection=yes;"
)

try:
    conn = pyodbc.connect(connection_string)
    cursor = conn.cursor()
except pyodbc.Error as e:
    print("Error connecting to the database:", e)

def add_product(name, quantity, price):
    try:
        cursor.execute("INSERT INTO Product (name, stock_quantity, price) VALUES (?, ?, ?)", (name, quantity, price))
        conn.commit()
        print(f"Product '{name}' added successfully.")
        return True
    except pyodbc.Error as e:
        print("Error adding product:", e)
        return False

def get_all_products():
    try:
        cursor.execute("SELECT * FROM Product")
        products = cursor.fetchall()
        print(products)
        return products
    except pyodbc.Error as e:
        print("Error retrieving products:", e)
        return []

def delete_product(product_id):
    try:
        cursor.execute("DELETE FROM Product WHERE id = ?", (product_id,))
        conn.commit()
        print(f"Product with ID {product_id} deleted successfully.")
        return True
    except pyodbc.Error as e:
        print("Error deleting product:", e)
        return False

def update_product(product_id, name=None, quantity=None, price=None):
    try:
        if name is not None:
            cursor.execute("UPDATE Product SET name = ? WHERE id = ?", (name, product_id))
        if quantity is not None:
            cursor.execute("UPDATE Product SET stock_quantity = ? WHERE id = ?", (quantity, product_id))
        if price is not None:
            cursor.execute("UPDATE Product SET price = ? WHERE id = ?", (price, product_id))
        conn.commit()
        print(f"Product with ID {product_id} updated successfully.")
        return True
    except pyodbc.Error as e:
        print("Error updating product:", e)
        return False
