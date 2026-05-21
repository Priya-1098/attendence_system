from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})
CORS(app)

def init_db():
    conn = sqlite3.connect('attendance.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            date TEXT NOT NULL,
            status TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

init_db()

@app.route('/add_attendance', methods=['POST'])
def add_attendance():

    data = request.json

    student_name = data['student_name']
    date = data['date']
    status = data['status']

    conn = sqlite3.connect('attendance.db')
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO attendance (student_name, date, status)
        VALUES (?, ?, ?)
    ''', (student_name, date, status))

    conn.commit()
    conn.close()

    return jsonify({"message": "Attendance Added Successfully"})


@app.route('/get_attendance', methods=['GET'])
def get_attendance():

    conn = sqlite3.connect('attendance.db')
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM attendance')

    rows = cursor.fetchall()

    attendance_list = []

    for row in rows:
        attendance_list.append({
            "id": row[0],
            "student_name": row[1],
            "date": row[2],
            "status": row[3]
        })

    conn.close()

    return jsonify(attendance_list)


if __name__ == '__main__':
    import os

port = int(os.environ.get("PORT", 5000))

app.run(host="0.0.0.0", port=port)