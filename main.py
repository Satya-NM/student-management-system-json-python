import json

def load_students():
    try:
        with open("students.json",'r')as file:
            students=json.load(file)
            return students
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        raise ValueError("students.json is corrupted !, please fix the file !")from error

def add_student():
    while(True):
        name=input("Enter student name :").strip()
        if name=="":
            print("Name can't be empty !") 
            continue
        break
    while(True):
        course=input("Enter student course : ").strip()
        if course=="":
            print("Course can't be Empty !")
            continue
        break
    while(True):
       try:
           age=int(input("Enter student age :"))
           if age<=0:
               print("age must be greater then zero  ")
               continue
           break
       except ValueError:
           print("you have enter a invalid age please enter again !")

    students=load_students()

    next_id = max(
    (student["id"] for student in students),default=0) + 1
    
    student={
        "id":next_id,
        "name":name,
        "age":age,
        "course":course
    }
    students.append(student)

    with open("students.json",'w')as file:
        json.dump(students,file,indent=4)

    print("student added successfully !")

def view_student():
    students=load_students()
    
    if len(students)==0:
        print("NO STUDENT RECORD FOUND !")
    else:
        print('\n----------STUDENT RECORDS-------------')
        for student in students:
            print("ID :",student['id'])
            print("NAME :",student['name'])
            print("AGE :",student['age'])
            print("COURSE :",student['course'])
            print("---------------------------------------")

def search_student():
    while(True):
        try:
            stu_id=int(input('Enter student id , you want to search :'))
            if stu_id<=0:
                print("id can't be zero or negetive number !")
                continue
            break
        except ValueError:
            print("Enter a valid id ! , please enter correct id again ")

    students=load_students()

    found=False
    for student in students:
        if stu_id==student['id']:
            print("ID :",student['id'])
            print("NAME :",student['name'])
            print("AGE :",student['age'])
            print("COURSE :",student['course'])
            found=True
            break
    if found==False:
        print("Student not found !")
def update_student():
    while(True):
        try:
            stu_id=int(input("Enter a student id you want to updates it's details :"))
            if stu_id<=0:
                print("Id can't be zero or negetive number !")
                continue
            break
        except ValueError:
            print("Enter a valid id !")

    students=load_students()

    found=False
    for student in students:
        if stu_id==student['id']:
            while(True):
                name=input("Enter the updated name :").strip()
                if name=="":
                    print("Name can't be Empty !")
                    continue
                break        
            while(True):
                try:
                    age=int(input("Enter the updated age :"))
                    if age<=0:
                        print("the age can't be zero or less then zero :")
                        continue
                    break
                except ValueError:
                    print("you have enter a invalid age ,so enter the age again !")                   
            while(True):   
                course=input("Enter the updated course :").strip()
                if course=="":
                    print("Course name can't be empty !")
                    continue
                break
            student['name']=name
            student['age']=age
            student['course']=course

            with open("students.json",'w')as file:
                json.dump(students,file,indent=4)
            print("Student details updated successfully !")
            found=True
            break

    if found==False:
        print("Student not found !")

def delete_student():
    while(True):
        try:
            stu_id=int(input("Enter student id for delete details !"))
            if stu_id<=0:
                print("Id can't be zero or negetive number !")
                continue
            break
        except ValueError:
            print("Enter a valid id !")

    students=load_students()

    found=False
    for student in students:
        if stu_id==student["id"]:
            students.remove(student)
            with open("students.json",'w')as file:
                json.dump(students,file,indent=4)
            print("Student details delete successfully !")
            found=True
            break

    if found==False:
        print("Student not found   !")

def main():
    while True:

        print("\n==========STUDENT MANAGEMENT SYSTEM==========\n")
        print("1. Add Student !")
        print("2. View all Student !")
        print("3. Search Student !")
        print("4. Update Student !")
        print("5. Delete Student !")
        print("6. Exit !")

        choice=input("Enter your choice :")

        if choice=="1":
            add_student()
        elif choice=="2":
            view_student()
        elif choice=="3":
            search_student()
        elif choice=="4":
            update_student()
        elif choice=="5":
            delete_student()
        elif choice=="6":
            print("Thank you using Student management system !")
            break
        else:
            print("Invalid choice ! ,please try again ")

if __name__=="__main__":
    main()
    