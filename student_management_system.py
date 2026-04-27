def add_student():
    rollno=(input("Enter Roll.No : "))
    name=input("Enter Your Name : ")
    marks=(input("Enter Marks : "))
    with open("student.txt","a") as f:
        f.write(f"{rollno},{name},{marks}\n")
    print("Student detail added successfully")

def View_students():
    with open("student.txt","r") as f:
        lines=f.readlines()
        print("List of all students : ")
        for line in lines:
            print(line.strip().split(","))

def search_students():
    rollno=(input("Enter Roll.No : "))
    with open("student.txt","r") as f:
        lines=f.readlines()
        for line in lines:
            data=line.strip().split(",")
            if rollno == data[0]:
                print("Student Details for which you have searched : ")
                print(f"Rollno. , Name , Marks : {line}")
                break
        else:
            print("Student not found")

def delete_student():
    rollno=(input("Enter Roll.No : "))
    with open("student.txt","r") as f:
        lines=f.readlines()
        found=False
        with open("student.txt","w") as f:
            for line in lines:
                data=line.strip().split(",")
                if rollno == data[0]:
                   found=True
                   continue
                else:
                   f.write(line)
        if found:
            print("Students Deleted Successfully")
        else:
            print("Student Not Found")

while True:
    print("Menu : \n 1. Add Student \n 2. View Students\n 3. Search Student \n 4. Delete Student \n 5. Exit ")
    student_choice=int(input("Choice from menu : "))

    if student_choice==1:
        add_student()
    elif student_choice==2:
        View_students()
    elif student_choice==3:
       search_students()
    elif student_choice==4:
       delete_student()
    elif student_choice==5:
       print("Exiting Program..")
       break
    else:
       print("Invalid Choice")

'''def delete_student():
    rollno=(input("Enter Roll.No : "))

    with open("student.txt","r") as f:
        lines=f.readlines()
    exists=any( rollno == line.strip(),split(",")[0] for line in lines)
        
    with open("student.txt","w") as f:
        for line in lines:
            data=line.strip().split(",")
            if rollno != data[0]:
                f.write(line)
    if exists:
        print("students deleted successfully")
    else:
        print("Student not Found")
 '''    
