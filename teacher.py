from person import Person

class Teacher(Person):
    def __init__(self, id, name, subjectT):
        self.__id=id
        self.__name=name
        self.__subjectT=subjectT
        super().__init__(id, name)
    def get_info(self):
        return f"ID: {self.__id}   Name: {self.__name}   Subject: {self.__subjectT}"
    def get_subject(self):
        return self.__subjectT