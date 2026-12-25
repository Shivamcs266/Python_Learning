# Part -1 "Python Introduction"
from doctest import Example
from tkinter import Variable

# 1.  What is Python ?
# Python is a high-level, interpreted programming language.
# it is used in several areas :
# - Web Development
# - Data Analytics
# - Artificial Intelligence (AI)
# - Machine Learning (ML)
# - Automation
# - Backend Developmentहै।

print("Hello World")
# Here print() is a built-in function, whose job is to show the output.

# 2. How does Python work ?
# Python code "print("Hello")" => Python Interpreter => Output"Hello"




# Python Day 01
# My first Python program

print("Hello Shivam!")
print("Welcome to Python Programming")
print("My learning journey starts today!")
print("I will become a Python Developer.")


# Part 2 – "Variables"

# Variable is a named storage location in which we store data.
# Exp- name = "Shivam"

# here:
# name	= Variable
# =	Assignment operator
# "Shivam" = Value

# Example of Variable

name = "Shivam"
age = 25
city = "Etawah"
salary = 20000

# Variable naming rules

# Variable names case-sensitive, not start with special characters, not start with numbers. Examples --

student_name = "Shivam"  # Correct
age1 = 25                # Correct

# 1age = 25               # Incorrect
# student name = "A"      # Incorrect
# student-name = "A"      # Incorrect


# Part 3 – "Python Data Types"

# Data Type         Example     	                Meaning
# str	           """Shivam""" 	                Text
# int	                25	                        Whole number
# float	                25.5	                    Decimal number
# bool	                True	                    Boolean value
# list	            [10, 20, 30]	                Collection
# tuple	            (10, 20)	                    Ordered collection
# dict	            "{""name"": ""Shivam""}"	    Key-value data
# set	            {10, 20, 30}	                Unique elements

# Practical: Data Types

name = "Shivam"
age = 25
height = 5.8
is_learning = True

print(type(name))
print(type(age))
print(type(height))
print(type(is_learning))


# Part 4 – "Comments, print() और type()"

# 1. print() Function :- to display the output on the screen.

name = "Shivam"
age = 25

print(name)
print(age)
print("My name is", name)

# 2. Comments :- write comments to explain the code.

# This is a single-line comment

#name = "Shivam"
#print(name)

# 3. type() Function
# Checks the data type of the variable.

name = "Shivam"
age = 25

print(type(name))
print(type(age))


# Part 5 – Hands-on Coding "Student Introduction Program"

# Day 01 - Student Introduction Program

student_name = "Shivam"
age = 25
city = "Etawah"
course = "Python Programming"
is_learning = True
goal = "Python Developer"
daily_study_hours = 2

# Display Student Information

print("===== Student Profile =====")

print("Name:", student_name)
print("Age:", age)
print("City:", city)
print("Course:", course)
print("Learning:", is_learning)
print("Goal:", goal)
print("Daily study hours:", daily_study_hours)

# Display Data Types

print("===== Data Types =====")

print(type(student_name))
print(type(age))
print(type(city))
print(type(course))
print(type(is_learning))
print(type(goal))
print(type(daily_study_hours))

