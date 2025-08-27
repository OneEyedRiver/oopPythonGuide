from person import Person

class Student(Person):
    def __init__(self, id, name):
        self.__id=id
        self.__name=name
        super().__init__(id, name)
        self.__subjects=[]

    def get_id(self):
        return self.__id
    def get_name(self):
        return self.__name
    def add_subjects(self):

        subName=input("Subject Name")
        
        self.__subjects.append({"name" : subName, "grade" : 0.0})

    def get_subjects(self):
        
     total=float(0)
     for sub in self.__subjects:
        print(f"Subject: {sub["name"]}  Grade: {sub["grade"]}   "  )
        total += sub["grade"]


     avg= total/ len(self.__subjects)
     print(avg)
    def add_grade(self, subject):
       grade= float(input("Grade:"))
       for sub in self.__subjects:
          if sub["name"]== subject:
             sub["grade"]=grade
             print("Success")
    def view_stud(self, subject):
       
       for sub in self.__subjects:
          if sub["name"]== subject:
             print(f"Name: {self.__name}  Grade: {sub["grade"]}   "  )

    def remove_subject(self,subject):
      
       self.__subjects=[sub for sub in self.__subjects if sub["name"] != subject]


    
    