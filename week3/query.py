import sys
sys.path.append('.')
from database import create_connection,create_courses,create_teachers,create_students,create_registerations
from management import add_course,add_teacher,add_student,student_registeration,view_students,query_students,view_registeration_details,delete_student # pyright: ignore[reportMissingModuleSource]
           
def stu_courses():
    conn=create_connection()
    cursor=conn.cursor()
    cursor.execute('SELECT c.id,c.name,COUNT(r.student_id) AS student_count FROM Courses c LEFT JOIN Registerations r ON c.id = r.course_id GROUP BY c.id, c.name;')
    print('How many students are registered in each course')
    rows=cursor.fetchall()
    for i in rows:
        print(i)
    conn.close()

def det_query():
    conn=create_connection()
    cursor=conn.cursor()
    cursor.execute('SELECT s.name,s.id FROM Students s JOIN Registerations r ON s.id = r.student_id GROUP BY s.id, s.name HAVING COUNT(r.course_id) > 1;')
    print('The names and student IDs of students who have enrolled in more than one course.')
    rows=cursor.fetchall()
    for i in rows:
        print(i)
    conn.close()


stu_courses()
det_query()

    
    
