class A:

  def do_something(self):

        print(" From class A ")

        #raise NotImplementedError(" Derived class  must Implement this method ")

class B(A):

    def do_something(self):

        print(" From class B ")



class C(A):

    def do_something(self):

        print(" From class C ")
    
     



my_instance = B()

#try:
my_instance.do_something()

#except NotImplementedError as w :

#print(" Caught Error : " , w )