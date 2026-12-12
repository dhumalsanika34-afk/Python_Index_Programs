class Library:

    def read(self):
        self.acc_no = input("Enter Accession Number: ")
        self.title = input("Enter Book Title: ")
        self.author = input("Enter Author Name: ")
        self.publisher = input("Enter Publisher: ")

    def compute(self):
        days = int(input("Enter number of days late: "))
        fine = days * 5
        print("Fine Amount: Rs.", fine)

    def display(self):
        print("\n--- Book Details ---")
        print("Accession Number:", self.acc_no)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Publisher:", self.publisher)


obj = Library()

obj.read()
obj.display()
obj.compute()