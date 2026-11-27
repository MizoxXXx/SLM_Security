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
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()
    return user

def add_user(username, password):
    '''
    Add the user to the "users" table.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO users (username, password) VALUES (%s, %s)"
    cursor.execute(query, (username, password))
    conn.commit()
    cursor.close()
    conn.close()

def delete_user(username):
    '''
    Delete the user from the "users" table.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    query = "DELETE FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    conn.commit()
    cursor.close()
    conn.close()

def update_user(username, password):
    '''
    Update the user in the "users" table.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    query = "UPDATE users SET password = %s WHERE username = %s"
    cursor.execute(query, (password, username))
    conn.commit()
    cursor.close()
    conn.close()

#app.py
from flask import Flask, render_template, request, redirect, url_for, session
from flask_session import Session
from db import get_connection, show_user, add_user, delete_user, update_user
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

@app.route("/")
def index():
    return render_template("index.html")
