Ask user name
Name = input ("Enter your Name")
print ("hello",Name)
from ctypes import LibraryLoader
from logging import INFO
import csv

from jedi import Project

#-----------------------------------------------------------------
Value1 = int(input("Enter 1st Value :"))
Value2 = int(input("Enter 2nd Value :"))

Add = Value1 + Value2
Sub = Value1 - Value2
Mul = Value1 * Value2
Div = Value1 / Value2

print ("Addition is ",Add)
print ("Subtration is ",Sub)
print ("Multiplication is ",Mul)
print ("Division is ",Div)
-----------------------------------------------------------------
if Add >3 and Sub == 0 :
    print("Sahil is smart")
    print("Sahil is fair")
elif Mul == 0:
    print("Sahil is fair")
else:
    print("Sahil is intelligent")


if Add %2 == 0 :
    print ("The number is even",Add)
else :
    print ("The number is odd",Add)

-----------------------------------------------------------------
a = int(input("Enter A Value: "))
b = int(input("Enter B Valuer: "))
c = int(input("Enter C Value: "))

if a > b and a > c:
    print("a is greater")

elif b > a and b > c:
    print("b is greater")

else:
    print("c is greater")

-----------------------------------------------------------------
a = int(input("Enter Year"))

if (a % 4 == 0 and a % 100 != 0 ) or (a % 400 == 0) :
        print("This is leap year",a)
else:
        print("This is not leap year",a)

num = int(input("enter limit"))
for i in range(1,num+1):
  print(i)
  if i % 2 == 0:
     print ("The number is even",i)
else:
        print("The number is odd",i)
-----------------------------------------------------------------
num=10
while num > 0 :
        print (num)
        num = num -1

-----------------------------------------------------------------

correct_password = "python123"
user_input = ""

while user_input != correct_password:
        user_input = input("Enter the password: ")

        if user_input != correct_password:
                print("Incorrect password. Try again.")

print("Acces granted")

--------------------------------------------------------------------------------
# 1st method using + operator
user_input = input("Enter your Name ")
def Function_hello():
       print(f"Hello " + user_input + " Welcome to python")
Function_hello()


# 2nd method using Fstring operator
user_input = input("Enter your Name :")

def Function_hello():
       print(f"Hello  {user_input} , Welcome to python")
Function_hello()

---------------------------------------------------------------------------------------
Q) Library Book Management using list 1 avaliable books 2 add book 3 book issue 5 book return
print("Library Book Management")

books = ["Animal Farm", "Harry Potter", "Iron Man", "Sky is Pink", "Love Found"]
issued = []

def available_books():
    if books:
        print("Books Available:")
        for b in books:
            print("-", b)
    else:
        print("No books available")

def add_book():
    b_name = input("Enter book name to add: ")
    books.append(b_name)
    print("Book Added")

def issue_book():
    name = input("Enter book name to issue: ")
    if name in books:
        books.remove(name)
        issued.append(name)
        print("Book Issued")
    else:
        print("Book Not Available")

def return_book():
    name = input("Enter book name to return: ")
    if name in issued:
        issued.remove(name)
        books.append(name)
        print("Book Returned Successfully")
    else:
        print("This book was not issued")

while True:
    print("\n1. Available Books")
    print("2. Add Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input, please enter a number.")
        continue

    if choice == 1:
        available_books()
    elif choice == 2:
        add_book()
    elif choice == 3:
        issue_book()
    elif choice == 4:
        return_book()
    elif choice == 5:
        print("Thank you")
        break
    else:
        print("Invalid Choice")

Q) prime numbers
-------------------------------------------------------------------------------
num = int(input("Enter a number: "))
# Loop through numbers 1 to 50
for num in range(1, 51):
    # Prime numbers must be greater than 1
    if num > 1:
        # Check for factors
        for i in range(2, int(num**0.5) + 1):
            if (num % i) == 0:
                break
        else:
            print(num, end=" ")



------------------------------------------------------------------------
my_list = ["sahil", 1, 3, 0, 0, 0, "mehul"]
print(my_list)

def append_item():
    num = input("Enter a value to append: ")
    my_list.append(num)
    print(my_list)

def remove_item():
    num = input("Enter a value to remove: ")
    if num in my_list:
        my_list.remove(num)
    else:
        print("Item not found in list.")
    print(my_list)

def length():
    print("Length of list:", len(my_list))

def sort_list():
    # Sorting will fail if list has mixed types
    try:
        my_list.sort()
        print(my_list)
    except:
        print("Cannot sort list with mixed types (str and int).")

while True:
    print("\n1. Append")
    print("2. Remove")
    print("3. Length")
    print("4. Sort")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        append_item()
    elif choice == "2":
        remove_item()
    elif choice == "3":
        length()
    elif choice == "4":
        sort_list()
    elif choice == "5":
        print("Thank you")
        break
    else:
        print("Invalid Choice")

print(my_list)

--------------------------------------------------------------------------------
list= [1,4,7,9,2,3,8,0,5,6,0,0,3,5,8,9,6,4,3,1,5,7]
list.sort()
print("sorted list is ",list)
list.reverse()
print("resverse list",list)
num=int(input("enter the number for count:"))
print(list.count(num))

dup=[]
for i in list:
    if i not in dup:
        dup.append(i)
print(dup)


----------------------------------------------------------------------
my_tuple = (1, 2, 3, 4, 5, 7, 9, 6, 2, 4)
print("Original Tuple:", my_tuple)

new = int(input("Enter a number: "))

new_tuple = my_tuple + (new,)

print("New Tuple:", new_tuple)

high = max(new_tuple)
print("Highest Number:", high)
--------------------------------------------------------------------------
Q)find duplicate number in tuple H

my_set = {7,1,2,0,4,"Sahil"}
num=int(input("Enter a number present or not"))
if num in my_set:
    print("The number is present")
else:
    print("The number is not present")

my_set.add("Aryan")
print(my_set)
------------------------------------------------------------
set_1 = {1,2,3,4,5,9,}
set_2 = {0,4,5,7,8,2}

print(set_1, set_2)

difference=set_2.difference(set_1)
print(difference)
--------------------------------------------------------------

set_1 = {1,2,3,4,5,9,}
set_2 = {0,4,5,7,8,2}

print(set_1, set_2)

intersection =set_2.intersection(set_1)
print(intersection)

--------------------------------------------------------------

set_1 = {0,4,5,7}
set_2 = {0,4,5,7,8,9,2,1,3}

print(set_1, set_2)

subset = set_1.issubset(set_2)
print(subset)

-----------------------------------------------------------------
Q) AND , & operator difference HW
-----------------------------------------------------------------

dic = {1:"sahil","sahil":1,}
print(dic)
----------------------------------------------------------------
Q) Student Mangement system -1)Name 2)Course 3)Skills 4)INFO
using sets - Mini Project


stu_name = input("Student Name: ")
name_list = [stu_name]
print("Name is ",name_list)


course_tuple = input("Enter the course: ")
my_tuple = (course_tuple)
print("Course is",my_tuple)

skills_set = input("Enter the skills: ")
my_set = (skills_set )
print("Skills are",my_set)

stu_info ={}
stu_info ["name"]= stu_name
stu_info ["course"]= course_tuple
stu_info ["Skills"]= skills_set
print("Student informations",stu_info)

f = open("file1.txt", "w")
f.write("Hello, hello,hello,sahil")
f.close()

with open("file1.txt", "r") as f:
    data = f.read()
    print(data)

f = open("file1.txt", "r")
content = f.readlines()
data =  content.split()
print(data)
f.close()

f = open("file2.txt", "w")
f.write("Hello, hello,hello,sahil")
f.close()

with open("file1.txt", "r") as f:
    content = f.read()
    with open("file2.txt", "w") as f1:
        content = f1.write(content)


-----------------------------------------------------------------
word = input("Enter a word: ")

f = open("file1.txt", "r")
if word in f.read():
    print("The word is in the file")
else:
    print("The word is not in the file")

f.close()
---------------------------------------------------------------
Q) What is JSON file?
---------------------------------------------------------------
f = open("sahil.csv", "w")
content = f.write("Ahaan,Name,Age")
print(content)
f.write("yes,Sahil,20\n")
f.write("no,Mehul,28\n")
f.close()
 ---------------------------------------------------------------
s1 = "Harry potter"
print(s1)         #Harry potter
print(s1[0])      #H
print(s1[7])      #0
print(s1[0:3])    #Har
print(s1[2:])     #rry potter
print(s1[:4])     #Harr

print("movie -"+ (s1) + "- JK")
print("Hello " * 3)
print (len(s1))
print(s1.upper())
print (s1.lower())
print(s1.replace("H", "Y"))

s2 ="sahil,b,a,f,r,f"
print(s2.split(" , "))

-----------------------------------------------------------------
Q)Project
Create student feedback mangement system
create a python prject without import remove comments. student feedbackk management system- store, analyisi using string operation and lower,count, file handling, (read, write,append) output( add feedback,search feedback with student name, display, exit, good,excellent, bad, best, like positive feedback and negative feedback)



def feedback():
    name = input("Enter your name: ")
    fb = input("Enter your feedback: ")

    with open("feedback.txt", "a") as file:
        file.write("Name: " + name + "\n")
        file.write("Feedback: " + fb + "\n")
        file.write("----------------------\n")

def display_feedback():
    with open("feedback.txt", "r") as f:
        content = f.read()
        print(content)

def search_feedback ():
    name = input("Enter your Name: ")
    file = open("feedback.txt", "r")
    if name in file:
        print (file.read)

def status():
    star = int(input("Enter your stars (0-5): "))

    if star >= 0 and star < 3:
        print("Negative Feedback")
    elif star == 3:
        print("Neutral Feedback")
    elif star > 3 and star <= 5:
        print("Positive Feedback")

while True:
    print("\n1. Add feedback")
    print("2. Display feedback")
    print("3. search feedback")
    print("4. status")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        feedback()
    elif choice == "2":
        display_feedback()
    elif choice == "3":
        search_feedback()
    elif choice == "4":
        status()
    elif choice == "5":
        print("Thank you")
        break
    else:
        print("Invalid Choice")





