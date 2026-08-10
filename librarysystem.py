class Book :
     
     def __init__(self , book_Title ,  price , publisher , page_count):
          
          self.book_title = book_Title

          self._price = price

          self.publisher = publisher

          self.page_count = page_count

          self.available = True

     def info(self):
          
       return f"Book Name:{self.book_title} and Price:{self._price} and Publisher:{self.publisher} and pagecount:{self.page_count}"
     

     def get_book_Title(self):
          
        return self.book_title


     def get_price(self):
          
        return self._price
      
     def get_publisher(self):
          
        return self.publisher
       
     def get_page_count(self):
          
        return self.page_count
     

     def set_book_title(self, new_title):

      self.book_title = new_title


     def set_price(self, new_price):

       self._price = new_price


     def set_publisher(self, new_publisher):

       self.publisher = new_publisher


     def set_page_count(self, new_page_count):

        self.page_count = new_page_count



class User:

    def __init__(self , Name , id , phone , email):

        self.name = Name

        self.__id = id

        self.__phone = phone

        self.__email = email

    def information(self):
       
       return f"My name is{self.name}, id user is : {self.__id}, phone user :{self.__phone} , email user is:{self.__email}"
    

    def get_name(self):
       
       return self.name 

    def get_id(self):

       return self.__id

    def get_phone(self):

       return self.__phone

    def get_email(self):

       return self.__email
           
    
    def set_name(self , new_name):
       
       self.name = new_name

    def set_phone(self ,new_phone):
       
       self.__phone = new_phone
     
    def set_email(self , new_email):

       if "@" in new_email:
          
          self.__email = new_email

       else:

           print(" Not found ")  





class Library:
    
    def __init__(self):
       self.books = []
       self.users = []

    def add_book(self,book):
       
       self.books.append(book)

    def add_user(self ,user):
       
       self.users.append(user)      

    def show_books(self):
       
       for book in self.books:
          print(book.info())

    
    def search_book(self ,title):
       
       for book in self.books:
          if book.book_title == title:
             
             return book
          
          else:
             
             return None
          

    def borrow_book(self ,title):

        book = self.search_book(title)

        if book :
           if book.available:
              book.available = False

              print("Book Brrowed")

           else:
              
              print("Book not available")         

    def return_book(self , title):
       
       book = self.search_book(title) 

       if book :
          
           if not book.available:
          
            book.available = True

            print(" The books have been returned")

           else:
          
             print(" This book is not available in the library") 


       else:
           
           print("Book not found")     


lib = Library()
book1 = Book("python Ai" , 200 , "Tech press" , 300)
lib.add_book(book1)

print("_____Displaying Books_______")
lib.show_books()            

print("\n _______Borrowing process_______")
lib.borrow_book("python Ai")
lib.borrow_book("python Ai")