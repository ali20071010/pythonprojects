class Member :
    def __init__(self , name):

        self.__name = name

    def say_hello(self):

        return f"Hello {self.__name}"    

    
    def get_name(self):

        return self.__name
    

    def set_name(self , new_name ):

        self.__name = new_name



one = Member(" Ali ")
print(one.get_name())    

one.set_name(" Ahmed ")
print(one.get_name())    








