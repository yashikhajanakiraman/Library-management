import mysql.connector
db = mysql.connector.connect(host="localhost",user="root",password="dbYASHr1!",database="library")
cursor = db.cursor()
# Create tables
cursor.execute("""CREATE TABLE IF NOT EXISTS Books (Book_no int NOT NULL PRIMARY KEY,
                                                                                                     Title varchar(255),
                                                                                                     Author varchar(255),
                                                                                                     Genre varchar(255),
                                                                                                     Quantity int)""")

cursor.execute("""CREATE TABLE IF NOT EXISTS Students(Roll_no  int UNIQUE PRIMARY KEY,
                                                                                                      Name varchar(255) NOT NULL,
                                                                                                      Class_Sec varchar(4) NOT NULL)""")

cursor.execute("""CREATE TABLE IF NOT EXISTS Borrowed_books(Roll_no int ,
                                                                                          Book_no int,
                                                                                          Title varchar(255),
                                                                                          Borrow_date DATE,
                                                                                          Return_date DATE,
                                                                                          FOREIGN KEY (Roll_no) REFERENCES Students(Roll_No),
                                                                                          FOREIGN KEY(Book_no) REFERENCES Books(Book_no)
                                                                                          )""")
#Data Validation
def chk_alpha(string):
    flag='N'
    while flag=='N':
        if string.isalpha()==True:
            flag='Y'
        else:
            print("Error!!!!!!! Enter alphabets.........")
            string=(input("Enter in alphabets:"))
    return(string)

# Function 1: Add student
def add_student(roll_no, name, class_sec):
    cursor.execute("INSERT INTO Students (Roll_no, Name, Class_Sec) VALUES (%s, %s, %s)", (roll_no, name, class_sec))
    db.commit()       

# Function 2: Display all students
def display_all_students():
    cursor.execute("SELECT * FROM Students")
    return cursor.fetchall()

# Function 3: Display borrowed books by student
def display_borrowed_books(roll_no):
    cursor.execute("SELECT * FROM Borrowed_books WHERE roll_no=%s", (roll_no,))
    return cursor.fetchall()

#Function 4:Modify student record
def modify_student_name(roll_no,New_name):
    cursor.execute("UPDATE  Students SET Name=%s where Roll_no=%s",(New_name,roll_no))
    db.commit()

def modify_student_class_sec(roll_no,New_class_sec):
    cursor.execute("UPDATE  Students SET Class_Sec=%s where Roll_no=%s",(New_class_sec,roll_no))
    db.commit()

# Function 5: Add book
def add_book(book_no,title, author, genre,quantity):
    cursor.execute("INSERT INTO books (Book_no,Title, Author,Genre,Quantity)VALUES (%s,%s, %s, %s,%s)",
                   (book_no,title, author,genre,quantity))
    db.commit()

# Function 6: Delete book
def delete_book(book_no):
    cursor.execute("DELETE FROM books WHERE Book_no=%s",(book_no,))
    db.commit()

# Function 7: Display all books
def display_all_books():
    cursor.execute("SELECT * FROM books")
    return cursor.fetchall()

# Function 8: Check availability of book
def check_availability(book_no):
    cursor.execute("SELECT quantity FROM Books WHERE Book_no=%s", (book_no,))
    return cursor.fetchone()[0]

# Function 9: Borrow book
def borrow_book(roll_no, book_no, borrow_date, return_date):
    cursor.execute("INSERT INTO Borrowed_books (Roll_no, Book_no, Borrow_date, Return_date) VALUES (%s, %s, %s, %s)",
                   (roll_no, book_no, borrow_date, return_date))
    cursor.execute("UPDATE Books SET quantity=quantity-1 WHERE Book_no=%s", (book_no,))
    db.commit()

# Function 10: Return book
def return_book(roll_no, book_no):
    cursor.execute("DELETE FROM Borrowed_books WHERE Roll_no=%s AND Book_no=%s", (roll_no, book_no))
    cursor.execute("UPDATE Books SET quantity=quantity+1 WHERE Book_no=%s", (book_no,))
    db.commit()

# Function 11: Modify book details
def modify_book_title(book_no,New_title):
    cursor.execute("UPDATE Books SET Title=%s where book_no=%s",(New_title,book_no))
    db.commit()

def modify_book_author(book_no,New_author):
    cursor.execute("UPDATE books SET Author=%s where book_no=%s",(New_author,book_no))
    db.commit()

def modify_book_genre(book_no,New_genre):
    cursor.execute("UPDATE books SET Genre=%s where book_no=%s",(New_genre,book_no))
    db.commit()

def modify_book_quantity(book_no,New_quantity):
    cursor.execute("UPDATE books SET Quantity=%s where book_no=%s",(New_quantity,book_no))
    db.commit()

# Function 12: Search book by title
def search_by_title(title):
    cursor.execute("SELECT * FROM Books WHERE Title=%s", (title,))
    return cursor.fetchall()

# Function 13: Search book by author
def search_by_author(author):
    cursor.execute("SELECT * FROM Books WHERE Author=%s", (author,))
    return cursor.fetchall()

# Function 14: Search book by genre
def search_by_genre(genre):
    cursor.execute("SELECT * FROM Books WHERE Genre=%s", (genre,))
    return cursor.fetchall()

#main
while True:
    print("Library Management System")
    print("1. Add student")
    print("2. Display all students")
    print("3. Display books borrowed by student")
    print("4.Modify student details")
    print("5. Add book")
    print("6. Delete book")
    print("7. Display all books")
    print("8. Check availability of a book")
    print("9. Borrow book")
    print("10. Return book")
    print("11. Modify Book details")
    print("12. Search book by title")
    print("13. Search book by author")
    print("14. Search book by genre")
    print("15. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        roll_no = int(input("Enter roll no: "))
        name = input("Enter name: ")
        chk_alpha(name)
        class_sec = input("Enter class and section: ")
        add_student(roll_no, name, class_sec)
        print("Student record added..............")
        
    elif choice == 2:
        print("Students are..................")
        print(display_all_students())
        
    elif choice == 3:
        roll_no = int(input("Enter roll no: "))
        print("Books borrowed are...................")
        print(display_borrowed_books(roll_no))
        
    elif choice==4:
        rn=int(input("Enter role number:"))
        print("Modify Student details by.......")
        print("1.Name")
        print("2.Class&Sec")
        ch=int(input("Enter your choice(1-2):"))
        if ch==1:
            New_name=(input("Enter New Name:"))
            modify_student_name(rn,New_name)
            chk_alpha(New_name)
            print("Name modified....")
            continue
        elif ch==2:
            New_class_sec=(input("Enter New Class&Sec:"))
            modify_student_class_sec(rn,New_class_sec)
            print("Class&sec  modified....")
            continue
        else:
            print("Invalid choice try again......................")
            
    elif choice == 5:
        book_no=int(input("Enter book number:"))
        title = input("Enter title: ")
        author = input("Enter author: ")
        genre= input("Enter genre: ")
        quantity = int(input("Enter quantity: "))
        add_book(book_no,title, author, genre,quantity)
        print("Book details added")
        
    elif choice == 6:
        book_no = int(input("Enter book_no: "))
        delete_book(book_no)
        print("Book details deleted")
        
    elif choice == 7:
        print("Books are................")
        print(display_all_books())
        
    elif choice == 8:
        title = input("Enter title: ")
        print("Book availability is:",check_availability(title))
        
    elif choice == 9:
        roll_no = int(input("Enter roll no: "))
        book_no = input("Enter book no: ")
        from datetime import datetime
        from datetime import timedelta
        borrow_date=input("Date of borrowing(YYYY-MM-DD 00:00:00):")
        Begindate = datetime.strptime(borrow_date, "%Y-%m-%d %H:%M:%S")
        return_date = Begindate + timedelta(days=7)
        print("Date of return:",return_date)
        borrow_book(roll_no, book_no, borrow_date, return_date)
        print("Borrowing has been recorded.......")
        
    elif choice == 10:
        roll_no = int(input("Enter roll no: "))
        book_no= input("Enter book no: ")
        return_book(roll_no, book_no)
        print("Return has been recorded..................")
        
    elif choice==11:
        bn=int(input("Enter book number:"))
        print("Modify Book details.......")
        print("1.Title")
        print("2.Author")
        print("3.Genre")
        print("4.Quantity")
        ch=int(input("Enter your choice(1-4):"))
        if ch==1:
            New_title=(input("Enter New Title:"))
            modify_book_title(bn,New_title)
            print("New title has been modified........")
            continue
        elif ch==2:
            New_Author=(input("Enter New Author Name:"))
            modify_book_author(bn,New_Author)
            print("New author has been modified........")
            continue
        elif ch==3:
            New_genre=(input("Enter New Genre:"))
            modify_book_genre(bn,New_genre)
            print("New author has been modified........")
            continue
        elif ch==4:
            New_quantity=int(input("Enter New Quantity:"))
            modify_book_quantity(bn,New_quantity)
            print("New quantity has been modified........")
            continue
        else:
            print("Invalid choice try again......................")
            
    elif choice == 12:
        title = input("Enter title: ")
        print(search_by_title(title))
        
    elif choice == 13:
        author = input("Enter author: ")
        print(search_by_author(author))
        
    elif choice == 14:
        genre = input("Enter genre: ")
        print(search_by_genre(genre))
        
    elif choice == 15:
        break
    
    

    
