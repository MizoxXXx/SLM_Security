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
    query = "SELECT * FROM users WHERE username = %s"
    values = (username,)
    cursor.execute(query, values)
    user = cursor.fetchone()
    connection.close()
    return user

def show_all_users():
    '''
    Get all the information from the "users" table.
    Return all the users.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users"
    cursor.execute(query)
    users = cursor.fetchall()
    connection.close()
    return users

def add_user(username, password):
    '''
    Add the user with the "username" and "password" specified to the "users" table.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "INSERT INTO users (username, password) VALUES (%s, %s)"
    values = (username, password)
    cursor.execute(query, values)
    connection.commit()
    connection.close()

def delete_user(username):
    '''
    Delete the user with the "username" specified from the "users" table.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "DELETE FROM users WHERE username = %s"
    values = (username,)
    cursor.execute(query, values)
    connection.commit()
    connection.close()

def update_user(username, password):
    '''
    Update the user with the "username" specified to the "users" table.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    query = "UPDATE users SET password = %s WHERE username = %s"
    values = (password, username)
    cursor.execute(query, values)
    connection.commit()
    connection.close()

#app.py
from flask import Flask, render_template, request, redirect, url_for, session
from database import show_user, show_all_users, add_user, delete_user, update_user