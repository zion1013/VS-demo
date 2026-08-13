class Students:
    def __init__(self, name, age, address,ID):
        self.name = name
        self.age = age
        self.address = address
        self.ID = ID

    #display all students   sort by age
    def display_students(self):
        Students.students_list.sort(key=lambda x: x.age)
        for student in Students.students_list:
            print(f"Name: {student.name}, Age: {student.age}, Address: {student.address}, ID: {student.ID}")
 

if __name__ == "__main__":
    students_list = []
    print("Please insert student information!")
    name=input(print("Enter student name:"))
    age=int(input(print("Enter student age:")))
    address=input(print("Enter student address:"))
    ID=input(print("Enter student ID:"))
    c=students_list.append(Students(name, age, address, ID))
    p=Students(name, age, address, ID)
    p.display_students()

    