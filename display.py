from student import Student
from teacher import Teacher


students={}
teachers={}


def regTeacher():
    teachID=input("Teacher ID:")
    teachName=input("Teacher Name:")
    subjectT=input("Teacher Subject:")
    if teachID in teachers:
        print("teacher already exist")
    else: teachers[teachID]=Teacher(teachID, teachName, subjectT)

def regStudent():
    studID=input("Student ID:")
    studName=input("Student Name:")
   
    if studID in students:
        print("teacher already exist")
        
    else: students[studID]=Student(studID, studName)


def teachWhile():
    teachID=input("Teacher ID:")
    
    if teachID in teachers:
        print("--------------LOGED-IN-------------------")
        while True:
            print(f"1. Add Grade\n2. View Students \n3. View Info\n4. Exit\n5. Remove Student ")
            choice1= input(":")

            match choice1:
              case '1': 
                  studID=input("student ID:")
                  if studID in students:
                      students[studID].add_grade(teachers[teachID].get_subject())
                  else: print("No student Exist")
              case '2': 
                  for stud in students.values():
                      stud.view_stud(teachers[teachID].get_subject())
              case '3': 
                  print(teachers[teachID].get_info())
              case '4': 
                  break
              case '5': 
                studID=input("Student ID to be remove:")
                students[studID].remove_subject(teachers[teachID].get_subject())
    else:  print("No teacher exist")
            
            
def studWhile():
    StudID=input("Student ID:")
    
    if StudID in students:
        print("--------------LOGED-IN-------------------")
        while True:
            print(f"1. Add Subjects\n2. View Subjects and Average\n3. View Info\n4. Exit\n5. Remove Subject\n5. Average  ")
            choice1= input(":")

            match choice1:
              case '1': 
                  students[StudID].add_subjects()
              case '2': 
                  students[StudID].get_subjects()
              case '3': 
                  print(students[StudID].get_info())
              case '4': 
                  break
              case '5':
                    students[StudID].remove_subject(input("Subject Name:"))
              
                    

    else:  print("No student exist")
            

while True:
    print("Grade Management")
    print(f"1. Log-in as Students\n2. Log-in as Teacher\n3. Register as Student\n4. Register as Teacher\n5. Exit  ")
    choice1= input(":")

    match choice1:
        case '1': 
            studWhile()
        case '2': 
            teachWhile()
        case '3': 
            regStudent()
        case '4': 
            regTeacher()
        case '5': 
            break
        case '6': 
            for teach in teachers.values():
                print(teach.get_name())
        case '7': 
            for stud in students.values():
                print(stud.get_name())
        