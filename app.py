from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="suba@7860",
    database="student_db"
)

cursor = db.cursor()

# HOME (CREATE + READ)
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        id = request.form['id']
        name = request.form['name']
        age = request.form['age']
        dept = request.form['dept']
        marks = request.form['marks']

        cursor.execute("INSERT INTO students VALUES (%s,%s,%s,%s,%s)",
                       (id, name, age, dept, marks))
        db.commit()

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    return render_template('index.html', data=data)


# DELETE
@app.route('/delete/<int:id>')
def delete(id):
    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    db.commit()
    return redirect('/')


# EDIT PAGE
@app.route('/edit/<int:id>')
def edit(id):
    cursor.execute("SELECT * FROM students WHERE id=%s", (id,))
    student = cursor.fetchone()
    return render_template('edit.html', student=student)


# UPDATE
@app.route('/update', methods=['POST'])
def update():
    id = request.form['id']
    name = request.form['name']
    age = request.form['age']
    dept = request.form['dept']
    marks = request.form['marks']

    cursor.execute("""
        UPDATE students 
        SET name=%s, age=%s, department=%s, marks=%s 
        WHERE id=%s
    """, (name, age, dept, marks, id))

    db.commit()
    return redirect('/')


app.run(debug=True)