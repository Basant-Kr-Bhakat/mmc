from flask import Flask, render_template, request, redirect
from config import rooms, users, attendance_655
import datetime

app = Flask(__name__)

@app.route('/')
def dashboard():
    room_list = rooms.find()
    print("Room list:", room_list)  # Debug print

    return render_template('dashboard.html', rooms=room_list)

@app.route('/edit/<room_id>', methods=['GET', 'POST'])
def edit(room_id):
    if request.method == 'POST':
        password = request.form['password']
        user = users.find_one({'room_id': room_id, 'password': password})
        if user:
            students = user['students']
            return render_template('edit_form.html', students=students, room_id=room_id)
        else:
            return "Invalid password"
    return "Access denied"


@app.route('/submit_attendance', methods=['POST'])
def submit_attendance():
    room_id = request.form['room_id']
    total = int(request.form['total_students'])
    scheme = int(request.form['scheme'])  # 1, 2, or 3

    attendance_data = []
    for i in range(total):
        student = request.form[f'student_{i}']
        status = scheme if f'present_{i}' in request.form else 0
        attendance_data.append({'name': student, 'status': status})

    record = {
        "room_id": room_id,
        "attendance": attendance_data,
        "timestamp": datetime.datetime.now()
    }

    attendance_655.insert_one(record)
    return "Attendance submitted successfully!"



@app.route('/view/<room_id>')
def view_attendance(room_id):
    raw_records = attendance_655.find({'room_id': room_id}).sort('timestamp', 1)
    records = list(raw_records)  # Convert cursor to list

    dates = [r['timestamp'].strftime('%d/%m/%Y') for r in records]

    student_names = [entry['name'] for entry in records[0]['attendance']] if records else []

    matrix = []
    for name in student_names:
        row = {'name': name, 'statuses': []}
        for r in records:
            status = next((e['status'] for e in r['attendance'] if e['name'] == name), 0)
            row['statuses'].append(status)
        matrix.append(row)

    return render_template('view_attendance.html', room_id=room_id, dates=dates, matrix=matrix)


if __name__ == '__main__':
    app.run(debug=True)
