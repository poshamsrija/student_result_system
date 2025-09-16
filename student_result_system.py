# Student Result Management System

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
        self.total = sum(marks)
        self.average = self.total / len(marks)
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        if self.average >= 90:
            return "A+"
        elif self.average >= 80:
            return "A"
        elif self.average >= 70:
            return "B"
        elif self.average >= 60:
            return "C"
        else:
            return "F"

    def display_result(self):
        print("\n--- Student Report Card ---")
        print(f"Name       : {self.name}")
        print(f"Roll No.   : {self.roll_no}")
        print(f"Marks      : {self.marks}")
        print(f"Total      : {self.total}")
        print(f"Average    : {self.average:.2f}")
        print(f"Grade      : {self.grade}")
        print("---------------------------")


# Example usage
if __name__ == "__main__":
    name = input("Enter Student Name: ")
    roll_no = input("Enter Roll Number: ")
    subjects = int(input("Enter number of subjects: "))

    marks = []
    for i in range(subjects):
        mark = int(input(f"Enter marks for subject {i+1}: "))
        marks.append(mark)

    student = Student(name, roll_no, marks)
    student.display_result()
