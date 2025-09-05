 
# Part 1 SRMS Using Nested list

students_records = []
print("First Part of SRMS :")
def add_student():
    name = input("Enter student name:")
    roll_no = input("Enter student roll no:")
    course = input("Enter student course: ")
    marks = int(input("Enter student marks:"))
    students_records.append([name, roll_no, course, marks])
    print("Student added successfully...")

def display_records():
    if students_records:
        print("------------------")
        print("Students records")
        print("------------------")
        for student in students_records:
            print(f"Name: {student[0]}")
            print(f"Roll no: {student[1]}")
            print(f"Course: {student[2]}")
            print(f"Marks: {student[3]}")
            print("-----------------------")
    else:
        print("No record found. Enter records first")

def search_student():
    if students_records:
        roll_no = input("Enter roll no of student:")

        for index, student in enumerate(students_records):
            if roll_no == student[1]:
                return student, index       
        return None, None

    else:
        print("Unable to search. Please enter records first....")
        return None, None

def update_marks():
    student_found, index = search_student()
    if student_found is not None:
        print("---------------")
        print("Record Found")
        print("---------------")
        print(f"Name: {student_found[0]}")
        print(f"Roll No: {student_found[1]}")
        print(f"Course: {student_found[2]}")
        print(f"Marks: {student_found[3]}")
        print("---------------")
        update_marks = int(input("Enter marks to update:"))
        students_records[index][3] = update_marks
        print("Record Successfully updated...")
    else:
        print("Record not Found! \nUnable to update")
    
def delete_record():
    student_found, _ = search_student()
    if student_found is not None:
        students_records.remove(student_found)
        print("Deleted Record successfully")
    else:
        print("Record not found! \nUnable to delete")
    

def sort_records():
    if students_records:
        students_records.sort(key=lambda x:x[3], reverse=True)
        print("Records sorted by Marks successfully....")
        
    else:
        print("Empty Records!!! \nUnable to Sort")
    
while True:
    print("-----------------------------")
    print("-------Welcome To SRMS Menu----------")
    print("1. Add Student Record.")
    print("2. Display Student Records.")
    print("3. Search Student Record.")
    print("4. Update Student Record.")
    print("5. Delete Student Record.")
    print("6. Sort Records")
    print("7. Exit")
    print("-----------------------------")

    option = input("Enter your option:")

    if option == '1':
        add_student()
    elif option == '2':
        display_records()
    elif option == '3':
        student_, _ = search_student()
        if student_ is not None:
            print("---Student found---")
            print(f"Name: {student_[0]}")
            print(f"Roll no: {student_[1]}")
            print(f"Course: {student_[2]}")
            print(f"Marks: {student_[3]}")
        else:
            print("Record not found !!!")
    elif option == '4':
        update_marks()
    elif option == '5':
        delete_record()
    elif option == '6':
        sort_records()
    elif option == '7':
        print("Thank You For Visit.... ")
        break
    else:
        print("Invalid Choice Please Try Again")


 

# Part 2 ; SRMS using list of dictionary.... 
print("Second Part of SRMS ..")
students_records = []

def add_student():
   
    
    name = input("Enter Student Name: ")
    course = input("Enter Student Course: ")
    marks = int(input("Enter Student Marks: "))
    roll_no = input("Enter Student Roll No: ")
    for student in students_records:
        if student["roll_no"] == roll_no:
            print("Roll number already exists! Try again.")
            return
    
    student = {
        "name": name,
        "roll_no": roll_no,
        "course": course,
        "marks": marks
    }
    students_records.append(student)
    print("Student added successfully...")

def display_records():
    if students_records:
        print("------------------")
        print("Students records")
        print("------------------")
        for student in students_records:
            print(f"Name: {student["name"]}")
            print(f"Roll no: {student["roll_no"]}")
            print(f"Course: {student["course"]}")
            print(f"Marks: {student["marks"]}")
            print("-----------------------")
    else:
        print("No record found. Enter records first")

def search_student():
    if students_records:
        roll_no = input("Enter roll no of student: ")
        for index, student in enumerate(students_records):
            if roll_no == student["roll_no"]:
                return student, index
        return None, None
    else:
        print("Unable to search. Please enter records first....")
        return None, None

def update_marks():
    student_found, index = search_student()
    if student_found is not None:
        print("---------------")
        print("Record Found")
        print("---------------")
        print(student_found)
        new_marks = int(input("Enter marks to update: "))
        students_records[index]["marks"] = new_marks
        print("Record Successfully updated...")
    else:
        print("Record not Found! \nUnable to update")

def delete_record():
    student_found, _ = search_student()
    if student_found is not None:
        students_records.remove(student_found)
        print("Deleted Record successfully")
    else:
        print("Record not found! \nUnable to delete")

def sort_records():
    if students_records:
        students_records.sort(key=lambda x: x["marks"], reverse=True)
        print("Records sorted by Marks successfully....")
    else:
        print("Empty Records!!! \nUnable to Sort")

while True:
    print("-----------------------------")
    print("-------Welcome To SRMS Menu----------")
    print("1. Add Student Record.")
    print("2. Display Student Records.")
    print("3. Search Student Record.")
    print("4. Update Student Record.")
    print("5. Delete Student Record.")
    print("6. Sort Records")
    print("7. Exit")
    print("-----------------------------")

    option = input("Enter your option: ")

    if option == '1':
        add_student()
    elif option == '2':
        display_records()
    elif option == '3':
        student_, _ = search_student()
        if student_ is not None:
            print("---Student found---")
            print(student_)
        else:
            print("Record not found !!!")
    elif option == '4':
        update_marks()
    elif option == '5':
        delete_record()
    elif option == '6':
        sort_records()
    elif option == '7':
        print("Thank You For Visit.... ")
        break
    else:
        print("Invalid Choice Please Try Again")

