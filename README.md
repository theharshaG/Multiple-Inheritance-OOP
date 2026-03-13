# Multiple-Inheritance

# Student Result System using Multiple Inheritance (Python)

## Project Overview
This project demonstrates a **Student Result Management System** built using **Python Object-Oriented Programming (OOP)** and **Multiple Inheritance**.
The program stores student academic and sports marks, calculates the total marks, and displays the result when a user searches for a student using the roll number.
This project helps in understanding how **multiple inheritance works in Python classes**.

##  Features
- Store student name, roll number, and marks
- Combine academic and sports marks
- Search student by roll number
- Calculate total marks
- Display student result details
## Technologies Used
- Python
- Object-Oriented Programming (OOP)

##  How the Program Works
### 1️ Student Class
The **Student class** stores basic student information.
Attributes:
- Name
- Roll number
- Academic marks
- 
### 2️ Sports Class
The **Sports class** stores the student's sports marks.
Attribute:
- Sports marks
- 
### 3️ Result Class (Multiple Inheritance)

The **Result class inherits from both Student and Sports classes**.
class Result(Student, Sports)
This allows the class to access:
- Student details
- Sports marks
The program then calculates the **total marks**.

### 4️ Search Student

The program asks the user to enter a **roll number**.
- If the roll number exists → Student result is displayed.
- If not → "Student not found" message appears.

## Example Output:
Student Name: Harsha
Roll Number: 101
Academic Marks: 90
Sports Marks: 85
Total Marks: 175

## Author
Harsha G
Learning Python | Embedded Systems | IoT
