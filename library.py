class Book:
    def __init__(self, title, author, isbn, available=True):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.__available = available
    @property
    def available(self):
        return self.__available
    def __str__(self):
        return f"《{self.title}》 - {self.author} (ISBN: {self.isbn})"
    def __eq__(self, other):
        return self.isbn == other.isbn
    def borrow(self):
        if self.__available == True:
            self.__available = False
        else:
            print("已被借出")
    def return_book(self):
        self.__available = True

class Library:
    def __init__(self, name):
        self.__name = name
        self.books = []
    def add_book(self, book):
        if book in self.books:
            print("已存在")
        else:
            self.books.append(book)
            
    def remove_book(self, isbn):
        for b in self.books:
            if b.isbn == isbn:
                self.books.remove(b)
                return
        print("书不存在")

    def search(self, keyword):
        for b in self.books:
            if keyword in b.title or keyword in b.author:
                print(b)
        
    def show_all(self):
        for b in self.books:
            print(b) 

    def show_available(self):
        for b in self.books:
            if b.available == True:
                print(b)

    def save_to_file(self, filename):
        with open(filename, "w") as f:
            for b in self.books:
                f.write(f"{b.title},{b.author},{b.isbn},{b.available}\n")
    def load_from_file(self, filename):
        try:
            with open(filename, "r") as f:
                for line in f:
                    parts = line.strip().split(",")
                    available = parts[3] == "True"
                    book = Book(parts[0], parts[1], parts[2], available)
                    self.books.append(book)
        except FileNotFoundError:
            print("文件不存在")



lib = Library("城市图书馆")

lib.add_book(Book("Python编程", "张三", "001"))
lib.add_book(Book("数据结构", "李四", "002"))
lib.add_book(Book("算法导论", "王五", "003"))

lib.show_all()

lib.search("Python")       # 找到 Python编程
lib.search("李四")          # 找到 数据结构

lib.books[0].borrow()      # 借出 Python编程
lib.show_available()        # 只显示 数据结构 和 算法导论

lib.save_to_file("library.txt")

# 新建一个图书馆，从文件加载
lib2 = Library("新馆")
lib2.load_from_file("library.txt")
lib2.show_all()             # 和之前一样的数据