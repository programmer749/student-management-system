import json
import os
BASE_DIR=os.path.dirname(os.path.abspath(__file__))
FILE_PATH=os.path.join(BASE_DIR,"students.json")
try:
	with open(FILE_PATH,"r") as file:
		students=json.load(file)
except FileNotFoundError:
	students=[]
except json.JSONDecodeError:
	print("Error: students.json contains corrupted json data!")
	raise SystemExit
def save_students(students):
	with open(FILE_PATH,"w") as file:
		json.dump(students, file, indent=4)
def add_student(students):
	while True:
		try:
			no_of_students=int(input("Enter number of students you want to add:"))
			if no_of_students<=0:
				print("Please enter number greater than zero!")
			else:
				break
		except ValueError:
			print("Invalid Value!")
	i=0
	while i<no_of_students:
		student={}
		while True:
			student_id=input("Enter student id:").lower().strip()
			if student_id=="":
				print("Id cannot be empty!")
			else:
				duplicate=False
				for existing_student_id in students:
					if student_id==existing_student_id["student_id"].lower():
						duplicate=True
						break
				if duplicate:
					print("This id is already registered!")
				else:
					break
		while True:
			student_name=input("Enter student name:").strip()
			if student_name=="":
				print("Name cannot be empty!")
			else:
				break
		while True:
			try:
				student_marks=int(input("Enter student marks:"))
				if student_marks<0 or student_marks>100:
					print("Please enter correct marks!")
				else:
					break
			except ValueError:
				print("Invalid Value!")
		student["student_id"]=student_id
		student["student_name"]=student_name
		student["student_marks"]=student_marks
		students.append(student)
		print("==================")
		i+=1
def display_students(students):
	if len(students)==0:
		print("Students not found!")
		return
	else:
		count=1
		for student in students:
			print("Student no:",count)
			for key,value in student.items():
				print(key,":",value)
			print("====================")
			count+=1
def search_student_id(students):
	search_student_id=input("Enter id you want to search:").lower().strip()
	if search_student_id=="":
		print("search student id cannot be empty!")
	else:
		found=False
		for student in students:
			if search_student_id==student["student_id"]:
				found=True
				for key,value in student.items():
					print(key,":",value)
		if found==False:
			print("Id not found!")
def updated_student_marks(students):
	updated_student_id=input("Enter student id you want to update:").lower().strip()
	if updated_student_id=="":
		print("Updated student id cannot be empty!")
	else:
		found=False
		for student in students:
			if updated_student_id == student["student_id"]:
				found=True
				while True:
					try:
						updated_student_marks=int(input("Enter updated student marks:"))
						if updated_student_marks<0 or updated_student_marks>100:
							print("Please enter correct marks!")
						else:
								student["student_marks"]=updated_student_marks
								break
					except ValueError:
						print("Invalid Value!")
		if found==False:
			print("Id not found!")
def delete_student(students):
	delete_student_id=input("Enter student id you want to delete:").lower().strip()
	if delete_student_id=="":
		print("Delete student id cannot be empty!")
	else:
		found=False
		for student in students:
			if delete_student_id == student["student_id"]:
				found=True
				students.remove(student)
				print("Deleted successfully!")
				return
		if found==False:
			print("Id not found!")
def average_marks(students):
	if len(students)==0:
		print("Student not found!")
		return
	total_students=len(students)
	total=0
	for student in students:
		total+=student["student_marks"]
	average_marks=total/total_students
	print("Average marks:",average_marks)
def assign_grade(marks):
	if marks>=90:
		return "A+"
	elif marks>=80:
		return "A"
	elif marks>=70:
		return "B"
	elif marks>=60:
		return "C"
	elif marks>=50:
		return "D"
	else:
		return "F"
def show_menu():
	print("1.Add student")
	print("2.Display all students")
	print("3.Search student by id")
	print("4.Update student marks")
	print("5.Delete student")
	print("6.Calculate average marks")
	print("7.Assign grades")
	print("8.Exit")
def main():
	print("Student Management System:")
	print("=========================")
	while True:
		show_menu()
		try:
			choice=int(input("Enter your choice:"))
			if choice<=0 or choice>8:
				print("Please enter correct choice!")
				continue
		except ValueError:
			print("Invalid Value!")
			continue
		if choice==1:
			add_student(students)
			save_students(students)
		elif choice==2:
			display_students(students)
		elif choice==3:
			search_student_id(students)
		elif choice==4:
			updated_student_marks(students)
			save_students(students)
		elif choice==5:
			delete_student(students)
			save_students(students)
		elif choice==6:
			average_marks(students)
		elif choice==7:
			for student in students:
				student["grade"]=assign_grade(student["student_marks"])
				for key,value in student.items():
					print(key,":",value)
				print("=====================")
			save_students(students)
		elif choice==8:
			print("Goodbye!")
			break
if __name__=="__main__":
	main()