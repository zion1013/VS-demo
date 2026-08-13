class Students:
    students_list = []
    def __init__(self, name, age, address,ID):
        self.name = name
        self.age = age
        self.address = address
        self.ID = ID

    # add a student to the list of students
    def add_student(self):
        if self.ID in [student.ID for student in Students.students_list]:
            print(f"Student with ID {self.ID} already exists.")
            return
        else:
            Students.students_list.append(self)
            print(f"Student {self.name} added successfully.")

    #display all students   sort by age
    def display_students(self):
        Students.students_list.sort(key=lambda x: x.age)
        for student in Students.students_list:
            print(f"Name: {student.name}, Age: {student.age}, Address: {student.address}, ID: {student.ID}")

def main():
    p=Students('sam', 21, '124 Main St', '002')
    p1=Students('john', 24, '12r Main St', '003')
    p2=Students('zion', 23, '124] Main St', '004')
    p3=Students('hulk', 30, '124e Main St', '005')
    p4=Students('tim', 41, '124t Main St', '006')
    p.add_student()
    p1.add_student()
    p2.add_student()
    p3.add_student()
    p4.add_student()
    p.display_students()
    

if __name__ == "__main__":
    main() 
        
    