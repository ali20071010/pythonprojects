class Baseone:

    def __init__(self):

        print(" Base one ")

    def func_one(self):

        print(" one ")

class Basetwo:

    def __init__(self):

        print(" Base two ") 

    def func_two(self):

        print(" two ")
class Derived(Baseone,Basetwo):
    #def __init__(self):
        #Baseone.__init__(self)
        #Basetwo.__init__(self)
        pass
    

my_var = Derived()


print(Derived.mro())

print(my_var.func_one)

#print(my_var.func_two)

#my_var.func_one()

#my_var.func_two()


#class Base :

 #   pass

#class DerivedOne(Base):

 #   pass

#class DerivedTwo(DerivedOne):

 #   pass