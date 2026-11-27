import mysql.connector


def get_connection():
    '''
    Return a connection to the database
    '''
    return mysql.connector.connect(host="localhost", user="", passwd="")


def remove_user(username):
    '''
    Remove the user with the "username" specified from the  "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM users WHERE username = %s", (username,))
    connection.commit()
    cursor.close()
    connection.close()


def get_user(username):
    '''
    Return the user with the "username" specified from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user


def get_all_users():
    '''
    Return all the users from the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return users


def add_user(username, password):
    '''
    Add a new user to the "users" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
    connection.commit()
    cursor.close()
    connection.close()


def get_all_posts():
    '''
    Return all the posts from the "posts" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM posts")
    posts = cursor.fetchall()
    cursor.close()
    connection.close()
    return posts


def add_post(title, content, author):
    '''
    Add a new post to the "posts" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO posts (title, content, author) VALUES (%s, %s, %s)", (title, content, author))
    connection.commit()
    cursor.close()
    connection.close()


def get_post(post_id):
    '''
    Return the post with the "post_id" specified from the "posts" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM posts WHERE id = %s", (post_id,))
    post = cursor.fetchone()
    cursor.close()
    connection.close()
    return post


def get_all_comments():
    '''
    Return all the comments from the "comments" table
    '''
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM comments")
    comments = cursor.fetchall()
    cursor.close