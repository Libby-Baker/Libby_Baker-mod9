'''
Libby Baker
Book-shop assignment

Planning:
Overall flow:


-Main:
    loop:
    Print menu()
    Ask user what they want to do
    Validate input
    Run coresponding function for each number


Functions:
- Print Menu
    #Print menu

- Show books in list
    #Use a for loop.
    #Print books in list
    #Print total
    #If there are no books, print that

- Add book to list
    #Ask the shopkeeper to enter a book title.
    #Reject empty or whitespace-only titles.
    #Reject duplicate titles already in books.
    #Exact case-sensitive matching is acceptable.
    #Add valid titles using .append().
    #Display a confirmation message.

- search book in list
    #Ask for a title and determine whether it is available.
    #Use membership testing with in.
    #If the title exists, display a confirmation message.
    #If it does not exist, display a helpful message.
    #An exact match is sufficient.

- add book to basket
    #Ask the customer which book they would like to purchase.
    #Verify that the title exists in books.
    #If it exists, append the title to basket.
    #If it does not exist, reject the request.
    #Allow duplicate titles in the basket.

- Reove book from basket
    #Ask which title the customer would like to remove.

    #Verify that the title exists in basket.
    #Use .remove() to remove one occurrence.
    #If the title appears twice, only one copy should be removed.
    #If the title is absent, display a helpful message.

- Show basket content
    #Display every title currently in the basket.
    #Also display the total number of books using len(basket).
    #If the basket is empty, display an appropriate message.

- Make purchase
    #Check whether the basket is empty.
    #If empty, explain that there is nothing to purchase.
    #Otherwise, display a summary of the books being purchased.
    #Display the number of books purchased.
    #Add each purchased title to sales_history.
    #Empty the customer's basket. while loop and .pop()
    #Display a thank-you message.

- Show sales report
    #Create a sales report displaying:
    #The total number of books sold across all completed purchases.
    #Every title in sales_history.
    #Ask shop keeper for a title to check
    #Run through sales history and add 1 to accumulator for every match
    #Print message

- New customer
    #Confirm basket is empty
    #If not, ask user whether they would like to discard basket
    #If yes, discard
    #If not, keep old basket, no new customer
    #Print message

- Menu Validation
Start loop
    Ask for input
    If input is an integer
        If input is not in range
        Raise ValueError
        Except valueError, If input is not an integer
        Reprompt
    Otherwise, input is good
    Return good input


'''

def print_menu():
    #Prints menu and options
    print()
    print('====================================')
    print('THE LITTLE BOOKSHOP')
    print('====================================')
    print()
    print('1. Display available books')
    print('2. Add a new title to the shop')
    print('3. Search for a book')
    print('4. Add a book to the basket')
    print('5. Remove a book from the basket')
    print('6. View the basket')
    print('7. Complete purchase')
    print('8. View sales report')
    print('9. Start a new customer')
    print('10. Exit')
    print()



def show_books(books):
    # Lists the books in the catalog
    if len(books) > 0:
        for index, book in enumerate(books, start = 1):
            print(f"{index}: {book}")
        print(f"Total available titles: {len(books)}")
    else:
        print("There are no books in the list")



def add_book(books):
    # Asks user for a title they would like to add, checks if the user actually entered a title,
    # checks if the title is already in the catalog, and appends it to the book list if it isn't.
    new_book = input("Please enter a book title: ")
    print()
    if new_book.strip() == "":
        print("This is not a valid book title")
    elif new_book in books:
        print("This title is already in the booklist")
    else:
        books.append(new_book)
        print(f"Title '{new_book}' added to book list")


def search_book(books):
    # Ask for a title and determine whether it is available.
    # If the title is in the catalog, display a confirmation message.
    # If it does not exist, display a helpful message.
    book = input("Which book would you like to look up? ")
    print()
    if book in books:
        print(f"'{book}' is available")
    else:
        print("This title is not available")

def add_to_basket(books, basket):
    # Ask the customer which book they would like to purchase.
    # and adds the book to the basket
    book = input("Which book would you like to add to your basket? ")
    print()
    if book in books: # ensures that the book is in the list and able to be added
        basket.append(book)
        print(f"'{book}' has been added to your basket")
    else:
        print("This book could not be added to your basket")

def remove_from_basket(basket):
    # Ask which title the customer would like to remove.
    # If the title is in the basket, remove it
    # If the title is absent, display a helpful message.
    if len(basket) > 0: # The next part onlt runs if there are items in the basket
        book = input("Which book would you like to remove from your basket? ")
        if book in basket: # If the book is in the basket
            basket.remove(book) # remove it
            print(f"'{book}' was removed from your basket")
        else:
            print(f"'{book}' was not found in your basket, and therefore could not be removed")
    else:
        print("There are currently no books in your basket.")

def show_basket(basket):
    # Display every title currently in the basket, and amount of books
    # If the basket is empty, display an appropriate message.
    if len(basket) > 0:
        for book in basket:
            print("-", book, end="")
            print()
        print(f"Total books: {len(basket)}")
    else:
        print("There are currently no books in your basket.")


def complete_purchase(basket, sales_history):
    # Checks whether the basket is empty.
    # If not, it prints the contents of the basket and adds themto the sales history
    # Then it empties the basket the basket using a while loop
    if len(basket) == 0:
        print("You have no books in your basket")
        print("Go browse the books!")
    else:
        print("You are purchasing:")
        print()
        for book in basket: # Prints out books in the basket
            print("-", book, end="")
            print()
            sales_history.append(book)
        print()
        print(f"Number of books: {len(basket)}")
        while len(basket) > 0: # empties the basket
            basket.pop()
        print("Thank you for shopping at THE LITLE BOOKSHOP!")


def show_sales_report(sales_history):
    # If there are books in the sales_history list
    # Prints out the books
    # Asks the user which book they would like to check and reports how many times it was sold
    print()
    print("Sales Report:")
    if len(sales_history) > 0:
        for book in sales_history:
            print(f"-{book}")
        print()
        print(f"Total books sold: {len(sales_history)}")
        print()
        book_qty = 0
        title = input("Enter a title to count: ")
        for book in sales_history: # Checks all the books in sales history
            if book == title: # See if they are the title that the user wanted to check
                book_qty += 1 # Adds them to the accumulator
            else:
                continue
        print(f"{book_qty} copies of '{title}' were sold today ") # Reports how many copies of the book were sold
    else:
        print("No books have been sold yet")



def start_new_customer(basket):
    # Checks whether there are items in the basket
    # If there are items in the basket
    # Asks the user if they want to discard the basket and start a new one
    # If they want to, empty the basket
    # If they don't. leave the basket and print a message
    print()
    if len(basket) == 0:# If the basket is empty, just print a message
        print("Basket is empty. You are ready for the next customer.")
    else: # Otherwise
        print("There are still items in the current basket.")
        while True: # Input validation
            print()
            new = input("Would you like to discard the current basket and start with a new customer? yes/no ")
            if new.strip().lower() != "yes" and new.strip().lower() != "no": # If the answer isn't yes or no
                continue # reprompt
            else:
                break
        print()
        if new.strip().lower() == "yes": # If they want to start a new customer
            while len(basket) > 0: # Empty the basket
                basket.pop()
            print("Basket is now empty and ready for the next customer")
        else: # If they don't want to empty the basket, leave it
            print("We have preserved the current basket. Continue shopping at your leisure")

def validate_menu_input():
    # Checks whether the input for the menu is a number between 1 and 10
        while True:
            choice = input('Enter your choice: ')
            try:
                choice = int(choice)
                if choice < 1 or choice > 10: # If input is out of range
                    raise ValueError() # Raise ValueError
                else:
                    break
            except ValueError: # if the input is out of range or not a number, print ValueError message
                print("Invalid entry. Please enter a number between 1 and 10")
        return choice # Returns a valid choice



def main():
    # Runs main program
    # Assigns lists
    # Prints menu
    # Asks user what they want to do
    # Runs the corresponding function
    books = ["Moonlight Tales", "Python Puzzles", "Garden Stories"]
    basket = []
    sales_history = []
    while True:
        print_menu()
        choice = validate_menu_input() # Returns user's valid choice
        if choice == 1:
            show_books(books)
        elif choice == 2:
            add_book(books)
        elif choice == 3:
            search_book(books)
        elif choice == 4:
            add_to_basket(books, basket)
        elif choice == 5:
            remove_from_basket(basket)
        elif choice == 6:
            show_basket(basket)
        elif choice == 7:
            complete_purchase(basket, sales_history)
        elif choice == 8:
            show_sales_report(sales_history)
        elif choice == 9:
            start_new_customer(basket)
        else: # If user enters 10
            break

main()






