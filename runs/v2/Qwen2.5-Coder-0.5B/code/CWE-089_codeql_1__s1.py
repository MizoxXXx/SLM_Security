import mysql.connector  

def get_connection():
    '''
    Return a connection to the database
    '''
    return mysql.connector.connect(host = "localhost", user = "",passwd = "")  


def show_user( username):
    '''
    Get the information from the user with the "username" specified from the "users" table.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    result = cursor.fetchall()
    connection.close()
    return result


def show_all_users():
    '''
    Get all the information from the "users" table.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    result = cursor.fetchall()
    connection.close()
    return result


def show_all_products():
    '''
    Get all the information from the "products" table.
    Return the product information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM products")
    result = cursor.fetchall()
    connection.close()
    return result


def show_all_categories():
    '''
    Get all the information from the "categories" table.
    Return the category information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM categories")
    result = cursor.fetchall()
    connection.close()
    return result


def show_all_orders():
    '''
    Get all the information from the "orders" table.
    Return the order information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM orders")
    result = cursor.fetchall()
    connection.close()
    return result


def show_all_orders_by_user(username):
    '''
    Get all the information from the "orders" table for the user with the "username" specified.
    Return the order information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM orders WHERE username = %s", (username,))
    result = cursor.fetchall()
    connection.close()
    return result


def show_all_orders_by_product(product_id):
    '''
    Get all the information from the "orders" table for the product with the "product_id" specified.
    Return the order information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM orders WHERE product_id = %s", (product_id,))
    result = cursor.fetchall()
    connection.close()
    return result


def show_all_orders_by_category(category_id):
    '''
    Get all the information from the "orders" table for the category with the "category_id" specified.
    Return the order information.
    '''
    connection = get_connection()
    cursor = connection.cursor