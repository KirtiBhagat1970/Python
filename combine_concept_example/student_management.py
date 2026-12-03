# import grade
import threading
import time
from datetime import date


# Q1: Student Class

class Student:

    def __init__(self, roll_no, name, marks):

        self.roll_no = roll_no
        self.name = name
        self.marks = 0
        self.admission_date = date.today()

        self.set_marks(marks)

    # Q3: Getter

    def get_marks(self):

        return self.marks

    # Q3 and Q6: Setter with Exception

    def set_marks(self, marks):

        if marks < 0 or marks > 100:

            raise ValueError("Invalid Marks! Enter between 0 and 100")

        self.marks = marks

    # Q4 and Q8: Grade Calculation

    # def calculate_grade(self):

    #     return grade.calculate_grade(self.marks)

    # Q2 and Q7: Display Details

    def display(self):

        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())
        print("Admission Date:", self.admission_date)


# Q9: Inheritance and Method Overriding

class MeritStudent(Student):

    def calculate_grade(self):

        if self.marks >= 95:
            return "Excellent"

        elif self.marks >= 85:
            return "Very Good"

        else:
            return "Good"


# Q5: Department Container Class

class Department:

    def __init__(self, dept_name):

        self.dept_name = dept_name
        self.students = []

    def add_student(self, student):

        self.students.append(student)

    def display_students(self):

        print("\nDepartment:", self.dept_name)

        for s in self.students:

            s.display()
            print("------------------")


# Q10: Thread for Report Generation

def generate_report(student):

    print("\nGenerating Report...")

    time.sleep(2)

    print("Report Generated Successfully!")

    student.display()


# Main Program

try:

    s1 = Student(101, "Kirti", 85)

    s2 = Student(102, "Rahul", 92)

    s3 = MeritStudent(103, "Priya", 96)

    # Getter

    print("Marks:", s1.get_marks())

    # Setter

    s1.set_marks(90)

    print("Updated Marks:", s1.get_marks())

    # Department

    dept = Department("MCA")

    dept.add_student(s1)
    dept.add_student(s2)
    dept.add_student(s3)

    dept.display_students()

    # Exception Handling

    try:

        s1.set_marks(110)

    except ValueError as e:

        print("\nError:", e)

    # Thread

    t1 = threading.Thread(
        target=generate_report,
        args=(s1,)
    )

    t1.start()

    t1.join()

    print("\nMain Program Completed")

except ValueError as e:

    print("Error:", e)