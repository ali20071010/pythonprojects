class Food:

    def __init__(self , name , price):

        self.name = name

        self.price = price

        print(f"{self.name} is created from main class ")

    def eat(self):

        print(" Eat Method From Derived  class ")


class Apple(Food):

    def __init__( self , name , price):

        #Food.__init__(self , name)

        super().__init__(name , price)
             
        print(f"{self.name}  is created from Derived class And price is {self.price} ")


#food_one = Food("pizza")

food_one = Apple("meet" , 900)
food_one.eat()

