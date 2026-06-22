def add_book(catalog,book_id,title,author,year) :
    catalog[book_id] = (title,author,year)
def borrow_book(catalog,borrowed_books,book_id) :
    if book_id in catalog :
        if book_id not in borrowed_books :
            borrowed_books.append(book_id)
            print(f"book{book_id} borrewed successfully")
        else :
            print(f"book{book_id} is alredy borrowed")
    else :
        print(f" book{book_id} is does not exit in catalog")
def return_book(borrowed_books,book_id) :
    if book_id in borrowed_books :
        borrowed_books.remove(book_id)
        print(f"book{book_id} return succesfullly")
    else :
        print(f" book {book_id} was not  borrowed")
def register_member(members,member_id) :
                    members.add(member_id)
def show_avilable(catalog,borrowed_books) :
    print(" available books : ")
    for book_id,details in catalog.items() :
        if book_id not in  borrowed_books :
            title,author,year = details
            print(f"{book_id} : {title } | {author} | {year} ")

def main(): 
    catalog = {}
    borrowed_books = []
    members = set()
    add_book(catalog,1,"book1","pavan",2000)
    add_book(catalog,2,"book2","rishi",2001)
    add_book(catalog,3,"book3","sai",20002)
    add_book(catalog,4,"book4","mahesh",2003)
    register_member(members,1)
    register_member(members,2)
    register_member(members,3)
    register_member(members,2)
    print("register members :",members)
    borrow_book(catalog, borrowed_books, 1)
    borrow_book(catalog, borrowed_books, 2)
    print(" borrowed books : ", borrowed_books)
    return_book(borrowed_books,1)
    print(" borrowed books  :",borrowed_books)
    show_avilable(catalog,borrowed_books)
main()
