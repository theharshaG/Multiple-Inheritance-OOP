class Student:
    def __init__(self, name, roll, academic_marks):
        self.name = name
        self.roll = roll
        self.academic_marks = academic_marks


class Sports:
    def __init__(self, sport_marks):
        self.sport_marks = sport_marks


class Result(Student, Sports):
    def __init__(self, name, roll, academic_marks, sport_marks):
        Student.__init__(self, name, roll, academic_marks)
        Sports.__init__(self, sport_marks)

    def display_result(self):
        total = self.academic_marks + self.sport_marks
        print("\nStudent Name:", self.name)
        print("Roll Number:", self.roll)
        print("Academic Marks:", self.academic_marks)
        print("Sports Marks:", self.sport_marks)
        print("Total Marks:", total)


# Student records
s1 = Result("Harsha", 101, 90, 85)
s2 = Result("Rahul", 102, 80, 75)
s3 = Result("Anu", 103, 88, 90)

students = [s1, s2, s3]

# Ask user for roll number
search_roll = int(input("Enter Roll Number: "))

found = False

for student in students:
    if student.roll == search_roll:
        student.display_result()
        found = True

if not found:
    print("Student not found")
