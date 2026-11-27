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
    values = (username,)
    cursor.execute(query, values)
    user = cursor.fetchone()
    cursor.close()
    conn.close()
    return user

def show_all_users():
    '''
    Get all the information from the "users" table.
    Return all the users.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM users"
    cursor.execute(query)
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return users

def add_user(username, password):
    '''
    Add the user with the "username" and "password" specified to the "users" table.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO users (username, password) VALUES (%s, %s)"
    values = (username, password)
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()

def delete_user(username):
    '''
    Delete the user with the "username" specified from the "users" table.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    query = "DELETE FROM users WHERE username = %s"
    values = (username,)
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()

def update_user(username, password):
    '''
    Update the user with the "username" specified to the "users" table.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    query = "UPDATE users SET password = %s WHERE username = %s"
    values = (password, username)
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()

#app.py
from flask import Flask, render_template, request, redirect, url_for, session