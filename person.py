from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, id, name):
        self.__id=id
        self.__name=name
    def get_id(self):
        return self.__id
    def get_name(self):
        return self.__name
    
    def get_info(self):
        return f"ID: {self.__id}   Name: {self.__name} "