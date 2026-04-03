import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2

app = Flask(__name__)
CORS(app)

DATABASE_URL = os.getenv("DATABASE_URL") or "postgresql://appointment_db_hjgg_user:K9CRNXNL5ba1lfUGJyYZ09IS4yhdrk1h@dpg-d77psoh4bi0s73f327ng-a.oregon-postgres.render.com/appointment_db_hjgg"

def get_db():
    return psycopg2.connect(DATABASE_URL)

# Create tables
def init_db():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        name TEXT,
        email TEXT,
        password TEXT
    );
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS appointments (
        id SERIAL PRIMARY KEY,
        user_id INT,
        date TEXT,
        time TEXT,
        status TEXT
    );
    """)

    conn.commit()
    cur.close()
    conn.close()

init_db()

# Register
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    conn = get_db()
    cur = conn.cursor()

    cur.execute("INSERT INTO users (name,email,password) VALUES (%s,%s,%s)",
                (data['name'], data['email'], data['password']))
    conn.commit()

    cur.close()
    conn.close()
    return jsonify({"message": "Registered"})

# Login
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    conn = get_db()
    cur = conn.cursor()

    cur.execute("SELECT id,name FROM users WHERE email=%s AND password=%s",
                (data['email'], data['password']))
    user = cur.fetchone()

    cur.close()
    conn.close()

    if user:
        return jsonify({"id": user[0], "name": user[1]})
    return jsonify({"message": "Invalid"}), 401

# Book
@app.route('/appointments', methods=['POST'])
def book():
    data = request.json
    conn = get_db()
    cur = conn.cursor()

    cur.execute("INSERT INTO appointments (user_id,date,time,status) VALUES (%s,%s,%s,%s)",
                (data['user_id'], data['date'], data['time'], "Booked"))
    conn.commit()

    cur.close()
    conn.close()
    return jsonify({"message": "Booked"})

# Get appointments
@app.route('/appointments/<int:user_id>', methods=['GET'])
def get_appts(user_id):
    conn = get_db()
    cur = conn.cursor()

    cur.execute("SELECT id,date,time FROM appointments WHERE user_id=%s", (user_id,))
    data = cur.fetchall()

    cur.close()
    conn.close()

    return jsonify([
        {"id": d[0], "date": d[1], "time": d[2]} for d in data
    ])

# Delete
@app.route('/appointments/<int:id>', methods=['DELETE'])
def delete(id):
    conn = get_db()
    cur = conn.cursor()

    cur.execute("DELETE FROM appointments WHERE id=%s", (id,))
    conn.commit()

    cur.close()
    conn.close()
    return jsonify({"message": "Deleted"})

@app.route("/")
def hello_world():
    return "Hello World"

if __name__ == "__main__":
    app.run(debug=True)