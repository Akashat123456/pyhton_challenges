class Item:
    def __init__(self,title,author,publication_year,is_avl=True):
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self.is_avl = is_avl

    def checkout(self):
        self.is_avl = False

    def return_item(self):
        self.is_avl = True

    def __str__(self):
        return f"the title is {self.title} , author is {self.author} , this is published in {self.publication_year}, book is {"available" if self.is_avl else "not available"}"
    
class Book(Item):
    def __init__(self, title, author, publication_year, no_pages , is_avl =True):
        super().__init__(title, author, publication_year, is_avl)
        self.no_pages = no_pages

    def __str__(self):
        return f"{super().__str__()} and no of pages is {self.no_pages}"



class Dvd(Item):
    def __init__(self, title, author, publication_year,duration_minutes, reg_code,is_avl=True):
        super().__init__(title, author, publication_year, is_avl)
        self.duration_minutes = duration_minutes
        self.reg_code = reg_code

    def __str__(self):
        return f"{super().__str__()} , duration minutes is {self.duration_minutes}, region code is {self.reg_code}"
    

class Library:
    def __init__(self):
        self.catalog = []

    def add_item(self, item):
        self.catalog.append(item)

    def remove_item(self,title):
        for ind,item in enumerate(self.catalog):
            if title in item.title:
                self.catalog.pop(ind)
            else:
                print("item not found")

    def search(self,title):
        for item in self.catalog:
            if title in item.title:
                print(item)

    def display_items(self):
        for ind,item in enumerate(self.catalog):
            print(f"{ind+1}. {item}")

lib = Library()

b1 = Book("1984", "George Orwell", 1949, 328)
dvd1 = Dvd("Inception", "Christopher Nolan", 2010, 148, "Region 1")

lib.add_item(b1)
lib.add_item(dvd1)
lib.remove_item("1984")
lib.display_items()



