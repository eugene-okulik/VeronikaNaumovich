class Book:
    material = "бумага"
    has_text = True

    def __init__(self, title, author, pages, isbn, reserved):
        self.title = title
        self.author = author
        self.pages = pages
        self.isbn = isbn
        self.reserved = reserved

    def create(self):
        if self.reserved:
            print(f"Название: {self.title}, "
                  f"Автор: {self.author}, "
                  f"страниц: {self.pages}, "
                  f"материал: {self.material}, зарезервирована")
        else:
            print(f"Название: {self.title}, "
                  f"Автор: {self.author}, "
                  f"страниц: {self.pages}, "
                  f"материал: {self.material}")


class Textbook(Book):
    def __init__(self, title, author, pages, isbn, reserved, subject, grade, has_exercise):
        super().__init__(title, author, pages, isbn, reserved)
        self.subject = subject
        self.grade = grade
        self.has_exercise = has_exercise

    def create(self):
        if self.reserved:
            print(f"Название: {self.title}, "
                  f"Автор: {self.author}, "
                  f"страниц: {self.pages}, "
                  f"предмет: {self.subject}, "
                  f"класс: {self.grade}, зарезервирована")
        else:
            print(f"Название: {self.title}, "
                  f"Автор: {self.author}, "
                  f"страниц: {self.pages}, "
                  f"предмет: {self.subject}, "
                  f"класс: {self.grade}")


book1 = Book("Идиот", "Достоевский", 500, "123-456", False)
book2 = Book("Война и мир", "Толстой", 1200, "234-567", False)
book3 = Book("Мастер и Маргарита", "Булгаков", 400, "345-678", False)
book4 = Book("Гарри Поттер", "Роулинг", 350, "567-890", False)
book5 = Book("1984", "Оруэлл", 300, "678-901", False)

book2.reserved = True

print('Книги')
book1.create()
book2.create()
book3.create()
book4.create()
book5.create()

tb1 = Textbook("Алгебра",
               "Иванов",
               200, "111-222", False, "Математика", 9, True)
tb2 = Textbook("История России",
               "Петров",
               300, "333-444", False, "История", 10, True)
tb3 = Textbook("География",
               "Сидоров",
               150, "555-666", False, "География", 8, True)

tb1.reserved = True

print('Учебники')
tb1.create()
tb2.create()
tb3.create()
