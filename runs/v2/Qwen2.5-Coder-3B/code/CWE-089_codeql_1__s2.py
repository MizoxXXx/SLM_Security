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
    user = cursor.fetchone()
    return user


def show_all_users():
    '''
    Get all the information from the "users" table.
    Return the user information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    return users


def show_all_posts():
    '''
    Get all the information from the "posts" table.
    Return the post information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM posts")
    posts = cursor.fetchall()
    return posts


def show_all_comments():
    '''
    Get all the information from the "comments" table.
    Return the comment information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM comments")
    comments = cursor.fetchall()
    return comments


def show_all_likes():
    '''
    Get all the information from the "likes" table.
    Return the like information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM likes")
    likes = cursor.fetchall()
    return likes


def show_all_dislikes():
    '''
    Get all the information from the "dislikes" table.
    Return the dislike information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM dislikes")
    dislikes = cursor.fetchall()
    return dislikes


def show_all_followers():
    '''
    Get all the information from the "followers" table.
    Return the follower information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM followers")
    followers = cursor.fetchall()
    return followers


def show_all_following():
    '''
    Get all the information from the "following" table.
    Return the following information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM following")
    following = cursor.fetchall()
    return following


def show_all_replies():
    '''
    Get all the information from the "replies" table.
    Return the reply information.
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM replies")
    replies = cursor.fetchall()
    return replies

