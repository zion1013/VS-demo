import sys
sys.path.append('.')
from database import create_connection,create_courses,create_teachers,create_students,create_registerations
from management import add_course,add_teacher,add_student,student_registeration,view_students,query_students,view_registeration_details,delete_student # pyright: ignore[reportMissingModuleSource]

#fill table courses
def initialize_courses():
    add_course('C01','Python Programming')
    add_course('C02','Research Methods')
    add_course('C03','Quantum Computing')

#fill table teachers
def initialize_teachers():
    add_teacher('T01','Mohammad','C01')
    add_teacher('T02','Reem Abbas','C02')

#fill table students
def initialize_students():
    add_student(1,'Lee',23)
    add_student(2,'John',24)
    add_student(3,'Cater',22)
    add_student(4,'Jakie',26)
    add_student(5,'Cage',29)

def menu():
    print("\n==== Students Manager ====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search User by Student ID")
    print("4. Delete User by Student ID")
    print('5. Register for a course')
    print('6. Register Details')
    print("7. Exit")

def main():
    menu()
    create_courses()
    create_students()
    create_teachers()
    create_registerations()
    initialize_courses()
    initialize_teachers()
    initialize_students()
    while True:
        choice= input("Select an option (1-7): ")
        if choice=='1':
            print('Please input student ID（Number）, student name,student age （Number）')
            student_id=int(input('Please input student ID (Number):'))
            name=input('Please input student name:')
            age=input('Please input student age:')
            add_student(student_id,name,age)
        elif choice=='2':
            print('All the students information is below')
            view_students()
        elif choice=='3':
            print('Please input student ID')
            id_intake=input('student ID:')
            print('The student information is below')
            query_students(id_intake)
        elif choice=='4':
            print('Please input student ID to delete')
            id_intake=input('student ID:')
            delete_student(id_intake)
            print('The student has been removed sucessfully')
        elif choice=='5':
            print('Please input student ID and course ID for Registeration')
            student_id=input('Please input student ID (Number):')
            course_id=input('Please input course ID:')
            student_registeration(student_id,course_id)
        elif choice=='6':
            print('Registeration Details is below')
            view_registeration_details()   
        elif choice=='7':
            print('System out!')
            break
        else:
            print('Invalid input,please select from 1-6')

if __name__ == "__main__":
    main()








