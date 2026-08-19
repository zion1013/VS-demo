from database import create_connection
import sqlite3

#define function to input course information
def add_course(id,name):
    conn = create_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('INSERT INTO Courses (id, name) VALUES (?, ?)', (id, name))
        conn.commit()
    except sqlite3.IntegrityError:
        print(f"Error: Course {name} has been created!")
    conn.close()

#define function to input teacher information
def add_teacher(id,name,course_id):
    conn=create_connection()
    cursor=conn.cursor()
    try:
        cursor.execute('INSERT INTO Teachers (id, name, course_id) VALUES (?, ?, ?)', (id, name, course_id))
        conn.commit()
    except sqlite3.IntegrityError:
        print(f"Error: Teacher {name} has been created!")
    conn.close()

#define function to input student information
def add_student(id,name,age):
    conn=create_connection()
    cursor=conn.cursor()
    cursor.execute('Select id from Students where id= ?',(id,))
    Stu_id=cursor.fetchone()
    if Stu_id:
        print(f"Error: Student id {id} already exists! Select option 2 to view all students!")
    else:
        cursor.execute('INSERT INTO Students (id, name, age) VALUES (?, ?, ?)', (id, name, age))
        conn.commit() 
        print(f'Student {id} create sucessfully')
    conn.close()


#define function to input registeration information
def student_registeration(student_id,course_id):
    conn=create_connection()
    cursor=conn.cursor()
    cursor.execute('Select student_id from Registerations where student_id = ? and course_id= ?',(student_id,course_id))
    res=cursor.fetchone()
    if res:
        print(f"Error: Registeration for student {student_id} in course {course_id} has been created!")
    else:
        cursor.execute('INSERT INTO Registerations (student_id, course_id) VALUES (?, ?)', (student_id, course_id))
        conn.commit()
        print('Successfully registered')
    conn.close()

#define a funtion to view all students
def view_students():
    conn=create_connection()
    cursor=conn.cursor()
    cursor.execute('SELECT * FROM Students')
    rows=cursor.fetchall()
    for i in rows:
        print(i)
    conn.close()

#define a funtion to view all registeration
def view_registeration_details():
    conn=create_connection()
    cursor=conn.cursor()
    cursor.execute('SELECT * FROM Registerations') 
    rows=cursor.fetchall()
    for i in rows:
        print(i)
    conn.close()  

#define a function to querystudent by student_id 
def query_students(student_id):
    conn=create_connection()
    cursor=conn.cursor()
    cursor.execute('SELECT * FROM Students WHERE id=?', (student_id,))
    rows=cursor.fetchall()
    for i in rows:
        print(i)
    conn.close()
    

#define a function to delete a student by student_id 
def delete_student(student_id):
    conn=create_connection()
    cursor=conn.cursor()
    cursor.execute('DELETE FROM Students WHERE id=?', (student_id,))
    conn.commit()
    conn.close()
    print(f"Student with ID {student_id} has been deleted.")
