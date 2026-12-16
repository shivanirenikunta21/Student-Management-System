students={}
def add_students(students):
 student_id=int(input(" Enter Student   ID:" ))
 if student_id in students:
  print("student id already exists")
 else:
  student_name=input("Enter Student  Name:")
  marks=int(input("Enter Student marks:"))
  if marks>=0 and marks<=100:
    students[student_id]={
"name": student_name,
"marks": marks}
    print( "Student added successfully!" )
  else:
   print("enter valid marks")
  
def display_students(students):
 if not students:
  print(" no student found")
 else:
  for student_id, values in students.items():
   print("Student ID:", student_id)
   print("Name:", values["name"])
   print("Marks:", values["marks"])

def search_students(students):
 student_id=int(input("Enter Student ID :"))
 if student_id in students:
  print("Student found")
  print("Student ID:", student_id)
  print("Student Name:",      students[student_id]["name"])
  print("Marks:", students[student_id]["marks"])
 else:
  print("no student found")

def calculate_average(students):
 if not students:
  print(" students are not found ")
 else:
  print("Total number of students=",len(students))
  total=0
  for key, values in students.items():
   total=total+values["marks"]
  print("total marks=",total)
  avg=total/len(students)
  print("average marks=",avg)

def delete_students(students):
 user=int(input("enter the student id:"))
 if user in students:
  students.pop(user)
  print("Student deleted successfully!")
 else:
  print("student not found")

while True:
 print("STUDENT MANAGEMENT SYSTEM")
 print("1. Add Student")
 print("2. Display All Students")
 print("3. Search Student")
 print("4. Calculate Average Marks")
 print("5. Delete Student")
 print("6. Exit")

 number=int(input("Enter a number: "))

 if number==1:
   print("1. Add Student")
   add_students(students)
   
  
 elif number==2:
  print("2. Display All Students")
  display_students(students)
  
  
 elif number==3:
  print("3. Search Student")
  search_students(students)
  

 elif number==4:
  print("4. Calculate Average Marks")
  calculate_average(students)
  
  
 elif number==5:
  print("5. Delete Student")
  delete_students(students)
  
  
 elif number==6:
  print("6. Exit")
  break

 else:
  print("invalid choice ")