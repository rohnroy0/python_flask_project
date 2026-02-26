from flask import Flask,render_template
import mysql.connector


app = Flask(__name__)

DB_CONFIG = {
    'host': 'localhost',
    "user":"root",
    "password":"root",
    "database":"myServer"
}

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route('/user/add')
def add_user():
    conn = get_db_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO users (name, email) VALUES (%s, %s)"
    values = ("rohn","rohnroy007@gmail.com")

    cursor.execute(sql,values)
    conn.commit()

    cursor.close()
    conn.close()
    
    return "User added successfully!"



@app.route('/user/get')
def get_users():
    conn = get_db_connection()
    cursor = conn.cursor()

    sql = "SELECT * FROM users"
    cursor.execute(sql)

    users = cursor.fetchall()

    cursor.close()
    conn.close()

    return f"<h1> {str(users)}  </h1>"


@app.route('/user/update')
def update_user():
    conn = get_db_connection()
    cursor  = conn.cursor()

    sql = "UPDATE users SET name = %s WHERE name = %s"
    values = ("xxxx","rohn roy")

    cursor.execute(sql,values)
    conn.commit()

    cursor.close()
    conn.close()
    return "User updated successfully!"


@app.route('/user/delete')
def delete_user():
    conn = get_db_connection()
    cursor = conn.cursor()

    sql = "DELETE FROM users WHERE name = %s"
    values =  ("xxxx",)

    cursor.execute(sql,values)

    conn.commit()

    cursor.close()
    conn.close()
    return "User deleted successfully!"

@app.route('/')
def home():
    return "Hello, World!"



@app.route('/users')
def users():
    return "Users Page"


@app.route('/users/<username>')
def user_profile(username):
    return f"<h1> Hello {username}, welcome to your profile!</h1>"



@app.route('/html')
def html():
    return render_template('index.html')

app.run(debug=True)