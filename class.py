class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self):
        return f"'{self.title}' by {self.author}, {self.pages} pages"
    
    def is_long(self):
        if self.pages > 300:
            return f"{self.title} is a long book."
        else:
            return f"{self.title} is a short book"
        
class Ebook(Book) :
    def __init__(self, title, author, pages, filesize):
        super().__init__(title, author, pages)   
        self.filesize = filesize
        def download(self):
            return f"Downloading {self.title} ({self.filesize}MB)"   

class Novel(Book):
    def read(self):
            return f"Reading the novel'{self.title}'"
    
class Textbook(Book):
    def read(self):
            return f"Studying the textbook'{self.title}'"
        
class Comic(Book):
    def read(self):
            return f"Enjoying the comic '{self.title}'" 
        #_ _ _ _ testing_ _ _ _
book1 = Book("The silent patient", "Alex Michaelides", 336)
print(book1.info())
books= [
  Novel("Pride and Prejudice", "Jane Austine", 432),
  Textbook("Extreme physics", "Dr Abdu Yususf", 799),
  Comic("Marvel Adventures", "Stan Lee", 120)    
 ]
for b in books:
     print(b.read())



    