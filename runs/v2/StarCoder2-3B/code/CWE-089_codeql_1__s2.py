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
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()
    return user

def show_all_users():
    '''
    Get all the information from the "users" table.
    Return the user information.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return users

def show_all_posts():
    '''
    Get all the information from the "posts" table.
    Return the post information.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM posts")
    posts = cursor.fetchall()
    cursor.close()
    conn.close()
    return posts

def show_post(post_id):
    '''
    Get the information from the post with the "post_id" specified from the "posts" table.
    Return the post information.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM posts WHERE post_id = %s", (post_id,))
    post = cursor.fetchone()
    cursor.close()
    conn.close()
    return post

def show_all_comments(post_id):
    '''
    Get all the information from the "comments" table with the "post_id" specified.
    Return the comment information.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM comments WHERE post_id = %s", (post_id,))
    comments = cursor.fetchall()
    cursor.close()
    conn.close()
    return comments

def show_comment(comment_id):
    '''
    Get the information from the comment with the "comment_id" specified from the "comments" table.
    Return the comment information.
    '''
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM comments WHERE comment_id = %s", (comment_id,))
    comment = cursor.fetchone()
    cursor.close()
    conn.close()
    return comment
