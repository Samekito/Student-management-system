import json
import os
from student import Student
from helpers import calculate_average, get_letter_grade

DATA_FILE = "students_data.json"

class StudentManagementSystem:
    def __init__(self):
        self.students = {}
        self.load_data()

    def load_data(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r") as f:
                    data = json.load(f)
                    for name, student_data in data.items():
                        self.students[name] = Student.from_dict(student_data)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error loading data: {e}. Starting with an empty database.\n")

    def save_data(self):
        try:
            with open(DATA_FILE, "w") as f:
                data = {name: student.to_dict() for name, student in self.students.items()}
                json.dump(data, f, indent=4)
        except IOError as e:
            print(f"Error saving data: {e}\n")

    def add_student(self):
        name = input("Enter student name: ")
        if name in self.students:
            print("Student already exists!\n")
            return
            
        self.students[name] = Student(name)
        self.save_data()
        print(f"Student {name} added!\n")

    def add_grade(self):
        name = input("Enter student name: ")
        if name in self.students:
            try:
                grade = int(input("Enter grade: "))
                self.students[name].add_grade(grade)
                self.save_data()
                print("Grade added!\n")
            except ValueError:
                print("Invalid input! Please enter a valid integer for the grade.\n")
        else:
            print("Student not found!\n")

    def view_grades(self):
        name = input("Enter student name: ")
        if name in self.students:
            student = self.students[name]
            grades = student.grades
            if len(grades) > 0:
                average = calculate_average(grades)
                letter = get_letter_grade(average)
                print(f"\nStudent: {name}")
                print(f"Grades: {grades}")
                print(f"Average: {average:.2f}")
                print(f"Letter Grade: {letter}\n")
            else:
                print("No grades yet!\n")
        else:
            print("Student not found!\n")

    def show_menu(self):
        print("1. Add student")
        print("2. Add grade")
        print("3. View grades")
        print("4. Exit")
        print()

    def run(self):
        while True:
            self.show_menu()
            choice = input("Pick a number: ")
            
            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.add_grade()
            elif choice == "3":
                self.view_grades()
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Invalid choice!\n")

if __name__ == "__main__":
    system = StudentManagementSystem()
    system.run()
