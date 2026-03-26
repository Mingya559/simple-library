from datetime import datetime, timedelta, date
import hashlib

def accLogin():                 #defination of login
    print("***Account Login***")
    acc = input("Account ID:")                                  #user enter their account id
    pwd = input("Password:")                                    #user enter their password
    acclist = accListReset()                                    #reset the acclist
    accfound = False
    pwdfound = False
    for data in acclist:
        if data['account'] == acc:
            accfound = True                                     #account found
            pwdEnc = hashlib.md5(pwd.encode()).hexdigest()      #check with encrypted password
            if data['password'] == pwdEnc:
                pwdfound = True                                 #password match
                if data['permission'] == '0':                   #member permission, go to member defination
                    member(acc)
                elif data['permission'] == '1':                 #librarian permission, go to librarian defination
                    librarian(acc)
                elif data['permission'] == '2':                 #admin permission, go to admin defination
                    admin(acc)
    if accfound == False:                                       #account not found
        print("Account not found\n")
        accLogin()
    elif pwdfound == False:                                     #password not match
        print("Wrong password\n")
        accLogin()

def end():                                                                  #let user to choose login again or end the system
    choice = input("Do you want to end the system? (Y/N): ").upper()        #make the user input into uppercase
    if choice == "Y":
        print("Logging out...")
        exit()                                                              #end system
    elif choice == "N":
        print("Logging out...")
        accLogin()                                                          #go back to the login definition
    else:
        print("Unknown command") 
        end()

def accName(acc):                               #get the name of the account id
    acclist = accListReset()
    for data in acclist:
        if data['account'] == acc:
            return data['name']

def accAdd(permissionLVL):                                                      #add an account with the permission level (0:member, 1:librarian, 2:admin)
    acc = input("Account ID:")
    acclist = accListReset()
    for data in acclist:
        if data['account'] == acc:                                              #check if the account id exist
            print("Account already exists")
            accAdd(permissionLVL)
            return
    username = input("Username:")
    pwd = input("Password:")                                                    #permission level (0:member 1:librarian 2:admin)
    pwdEnc = hashlib.md5(pwd.encode()).hexdigest()                              #encrypt password (Message Digest Method 5)
    with open("account.txt","a") as file:
        file.write(f"{permissionLVL};{acc};{username};{pwdEnc};\n")             #append new account data into the file
    print("Account added")

def accSave(accList):                                       #save the data in the list to the text file
    with open("account.txt", "w") as file:
        for data in accList:
            file.write(f"{data['permission']};{data['account']};{data['name']};{data['password']};\n")

def accEdit(acc, permission):                                                   #edit account by using account id and permission to search that account
    acclist = accListReset()
    found = False
    for data in acclist:
        if data['account'] == acc and data['permission'] == permission:
            found = True                                                        #account found
            def accEditStart():
                print(f"Account:{data['account']}, Name:{data['name']} PermissionLevel:{data['permission']}")
                print("""What information of this account you want to edit?
                    1. Username
                    2. Password
                    3. Permission Level
                    4. Back""")
                def accEditChoice():                                            #make choice loop
                    choice = str(input(">>>"))
                    if choice == '1':                                           #change new username
                        newUsername = input("New Username:")
                        data['name'] = newUsername
                        accSave(acclist)                                        #save new username
                        print("Username updated")
                        accEditStart()
                    if choice == '2':                                           #change new password
                        newPwd = input("New password:")
                        conPwd = input("Confirm password:")
                        encPwd = hashlib.md5(newPwd.encode()).hexdigest()       #encoded password
                        if newPwd == conPwd:                                    #double check new password
                            data['password'] = encPwd
                            accSave(acclist)                                    #save new password
                            print("Password updated")
                        else:
                            print("Confirm password is different with new password")
                        accEditStart()
                    if choice == '3':                                           #change new permission level
                        newPermission = input("Permission Level:")
                        data['permission'] = newPermission
                        accSave(acclist)                                        #save new permission
                        print("Permission Level updated")
                        accEditStart()
                    if choice == '4':
                        return
                    else:
                        print("Unknown command")
                        accEditChoice()
                accEditChoice()
            accEditStart()
    if found == False:                                                          #account with permission level not found
        print("Account not found")

def accRemove(acc, permission):                                                                                 #remove an account
    acclist = accListReset()
    found = False
    for data in acclist:
        if data['account'] == acc:
            found = True
    if found == True:
        acclist = [data for data in acclist if data['account'] != acc]      #adding all account into the list except the account input
        accSave(acclist)                                                                                        #save account
        print("Account removed")
    else:
        print("Account not found")

def accListReset():                                                                                             #reset account list
    acclist = []                                                                                                #initialize an empty list
    with open("account.txt", "r") as file:
        for line in file:
            member = line.split(";")
            details = {'permission':member[0], 'account':member[1], 'name':member[2], 'password':member[3]}     #make account data into a dictionary
            acclist.append(details)                                                                             #save the dictionary into list
    return acclist

def accListShow(permission):
    acclist = accListReset()                                                                                    #reset account list
    for data in acclist:
        if data['permission'] == permission:                                                                    #print all account with the permission level
            print(f"Account ID:{data['account']}, Name:{data['name']}, PermissionLevel:{data['permission']}")

def accListSearch(acc, permission):                                                                             #search a account with the account id and permission level
    acclist = accListReset()                                                                                    #reset account list
    found = False
    for data in acclist:
        if data['account'] == acc and data['permission'] == permission:
            found = True                                                                                        #account found
            print(f"Account:{data['account']},  Name:{data['name']}, PermissionLevel:{data['permission']}")
    if found == False:                                                                                          #account not found
        print("Account not found")

def updateProfile(acc):
    acclist = accListReset()                                            #reset account list
    found = False
    for data in acclist:
        if data['account'] == acc:
            found = True                                                #account found
            print("""What you want to change with your profile information
                  1. Username
                  2. Password
                  3. Back""")
            def choiceUpdate():
                choice = input(">")
                if choice == '1':
                    newUsername = input("Enter a new username:")
                    data['name'] = newUsername                          #update new username
                    accSave(acclist)                                    #save new username
                    print("New username saved, please login again")
                elif choice == '2':
                    def changePwd():
                        oldPwd = input("Enter your old password:")                  #verify old password
                        oldPwdEnc = hashlib.md5(oldPwd.encode()).hexdigest()        #turn password into encrypted data
                        if data['password'] == oldPwdEnc:                           #and verify with the old encrypted password
                            newPwd = input("Enter your new password:")
                            newPwdConfirm = input("Confirm your new password:")
                            if newPwd == newPwdConfirm:
                                newPwdEnc = hashlib.md5(newPwd.encode()).hexdigest()    #encrypt new password
                                data['password'] = newPwdEnc
                                accSave(acclist)                                        #save new password
                                print("New password saved, please login again")
                            else:
                                print("Wrong password, please try again")
                                changePwd()
                        else:
                            print("Wrong password, please try again")
                            changePwd()
                    changePwd()
                elif choice == '3':                                                 #back to member defination
                    member(acc)
                else:
                    print("Unknown command")
                    choiceUpdate()
            choiceUpdate()
    if found == True:
        accLogin()                                                                  #re login after make change of account
    else:
        print("Account not found")

def bookAdd():                                                              #add a new book
    bookID = input("BookID:")
    bookList = bookListReset()
    for data in bookList:
        if data['id'] == bookID:                                            #verify if the book exists
            print("BookID already exists")
            bookAdd()                                                       #back to the loop
    bookTitle = input("Title:")
    bookAuthor = input("Author:")
    with open("books.txt", "a") as file:
        file.write(f"{bookID};{bookTitle};{bookAuthor};AVAILABLE;\n")     #append new book into the file
    print("Book added")

def bookSave(bookList):                             #save the dictionary of book in the list into the file
    with open("books.txt", "w") as file:
        for data in bookList:
            file.write(f"{data['id']};{data['title']};{data['author']};{data['status']};\n")

def bookRemove():                                                               #remove a book
    bookList = bookListReset()
    bookDel = input("Which book id you want to remove?\n>>>")
    found = False
    for book in bookList:
        if book['id'] == bookDel:
            found = True                                                        #book found
    if found == True:
        bookList = [book for book in bookList if book['id'] != bookDel]         #adding all the books inside the list except the book found back to the list
        bookSave(bookList)
        print("Book",bookDel,"removed")
    else:
        print("Book not found")

def bookEdit():                                                                             #edit a book
    bookList = bookListReset()                                                              #reset book list
    bookEdit = input("Which book id you want to edit?\n>>>")
    found = False
    for data in bookList:
        if data['id'] == bookEdit:
            found = True                                                                    #book found
            print(f"BookID:{data['id']}, Title:{data['title']}, Author:{data['author']}, Status:{data['status']}")
            print("""Which data of this book you want to edit with?
                    1. BookID
                    2. Title
                    3. Author
                    4. Status
                    5. Back""")
            def editChoice(data):
                choice = input(">>>")
                if choice == '1':
                    bookID = input("Enter the new book id:")
                    for id in bookList:
                        if id['id'] == bookID:                                            #verify if the book exists
                            print("BookID already exists")
                            bookEdit()
                    data['id'] = bookID                                                     #update new book id
                    bookSave(bookList)                                                      #save new book id
                    print("BookID updated")
                    editChoice(data)                                                            #back to the loop
                elif choice == '2':
                    bookTitle = input("Enter the new book title:")
                    data['title'] = bookTitle                                               #update new book title
                    bookSave(bookList)                                                      #save new book title
                    print("Book title updated")
                    editChoice(data)                                                            #back to the loop
                elif choice == '3':
                    bookAuthor = input("Enter the new author:")
                    data['author'] = bookAuthor                                             #update new book author
                    bookSave(bookList)                                                      #save book author
                    print("Book author updated")
                    editChoice(data)                                                            #back to the loop
                elif choice == '4':                                                         #change the book status from available to unavailable or from unavailable to available
                    if data['status'] == "UNAVAILABLE":
                        change = input("Do you want to change the status of this book to AVAILABLE? (Y/N)\n>>>")
                        if change.upper() == 'Y':
                            data['status'] = "AVAILABLE"
                            bookSave(bookList)                                              #save status
                            print("Book status updated")
                            editChoice(data)
                    elif data['status'] == "AVAILABLE":
                        change = input("Do you want to change the status of this book to UNAVAILABLE? (Y/N)\n>>>")
                        if change.upper() == 'Y':
                            data['status'] = "UNAVAILABLE"
                            bookSave(bookList)                                              #save status
                            print("Book status updated")
                            editChoice(data)
                    editChoice(data)
                elif choice == '5':
                    return
                else:
                    print("Unknown command")
                    editChoice(data)
            editChoice(data)
    if found == False:                                                                      #book not found
        print("Book not found")

def bookListReset():                                                                            #reset book list
    bookList = []                                                                               #initialize an empty list
    with open("books.txt", "r") as file:
        for line in file:
            books = line.split(";")
            details = {'id':books[0], 'title':books[1], 'author':books[2], 'status':books[3]}   #turn book data into dictionary
            bookList.append(details)                                                            #put the dictionary into the list
    return bookList

def bookListShow():
    booklist = bookListReset()                                  #reset book list
    for data in booklist:                                       #print all book in book list
        print(f"BookID:{data['id']}, Title:{data['title']}, Author:{data['author']}, Status:{data['status']}")

def bookListSearch(search):                                     #search book in list using id or title
    bookList = bookListReset()                                  #reset book list
    for data in bookList:
        if data['id'] == search:
            print(f"BookID:{data['id']}, Title:{data['title']}, Author:{data['author']}, Status:{data['status']}")
        elif data['title'] == search:
            print(f"BookID:{data['id']}, Title:{data['title']}, Author:{data['author']}, Status:{data['status']}")

def borrowBook(acc, bookID, loanDays):                                                          #make a loaned book of member
    bookList = bookListReset()                                                                  #reset book list
    for data in bookList:
        if data['id'] == bookID:
            if data ['status'] == "AVAILABLE":                                                  #member can only borrow book that is available
                bookTitle = data['title']
                dueDate = (datetime.now() + timedelta(days = loanDays)).strftime("%d %m %Y")    #calculate the due date with current date using loandays
                data['status'] = "UNAVAILABLE"                                                  #change the status of book to unavailable
                with open("loanedbooks.txt", "a") as file:
                    file.write(f"{acc};{bookID};{bookTitle};{dueDate};\n")                      #append new loaned book into the file
                print(f"Successful borrow book {bookID} to {acc} for {loanDays}Days")
            else:
                print("Book selected is UNAVAILABLE")
                break

def loanedBookSave(loanedBookList):                             #save loaned book list into the file
    with open("loanedbooks.txt", "w") as file:
        for data in loanedBookList:
            file.write(f"{data['account']};{data['id']};{data['title']};{data['duedate']};\n")

def loanedBookRemove(acc, bookID):                                                                                  #return loaned book
    loanedBookList = loanedBookReset()                                                                              #reset loaned book list
    found = False
    for book in loanedBookList:
        if book['id'] == bookID and book['account'] == acc:
            found = True                                                                                            #loaned book founded
    if found == True:
        bookList = bookListReset()                                                                                  #book list reset
        for book in bookList:
            if book['id'] == bookID:
                book['status'] = "AVAILABLE"                                                                        #set returned book status to available
        loanedBookList = [book for book in loanedBookList if (book['id'] != bookID and book['account'] != acc)]     #add the loaned book in the list except the book found back to the list
        loanedBookSave(loanedBookList)                                                                              #save loaned book list
        print(f"The bookID:{bookID} that account:{acc} borrowed has been returned")
    else:
        print("Book not found")

def loanedBookReset():                                                                              #reset loaned book list
    loanedBookList = []                                                                             #initialize an empty list
    with open("loanedbooks.txt", "r") as file:
        for line in file:
            books = line.split(";")
            details = {'account':books[0], 'id':books[1], 'title':books[2], 'duedate':books[3]}     #turn the loaned book data into a dictionary
            loanedBookList.append(details)                                                          #append the dictionary into a list
    return loanedBookList

def loanedBookShow(acc):                                    #show all the loaned book member have
    loanedBookList = loanedBookReset()                      #reset loaned book
    for data in loanedBookList:
        if data['account'] == acc:
            print(f"Account:{data['account']}, BookID:{data['id']}, Title:{data['title']}, Due Date:{data['duedate']}")
    return

def loanedBookCount(acc):                               #count the loaned book member have
    loanedBookList = loanedBookReset()                  #reset loaned book list
    loanedCount = 0
    for data in loanedBookList:
        if data['account'] == acc:
            loanedCount += 1                            #loaned book count + 1
    return loanedCount

def loanedBookOverdue(acc):                                                             #check if the member have a overdue loaned book
    loanedBookList = loanedBookReset()                                                  #reset the loaned book list
    duedate = []                                                                        #initialize an empty list
    for data in loanedBookList:
        if data['account'] == acc:
            duedates = data['duedate'].split(" ")
            details = {'day':duedates[0], 'month':duedates[1], 'year':duedates[2]}      #split date and assign them into day, month and year
            duedate.append(details)
    for date in duedate:                                                                #verify if the date is overdue, if yes return true
        if date['year'] < datetime.now().strftime("%Y"):
            return True
        elif date['month'] < datetime.now().strftime("%m"):
            return True
        elif date['month'] <= datetime.now().strftime("%m") and date['day'] < datetime.now().strftime("%d"):
            return True
        else:
            return False

def loanedBookOverdueCount(acc, bookID):                                                            #count the overdue fee
    loanedBookList = loanedBookReset()                                                              #reset loaned book list
    found = False
    for data in loanedBookList:
        if data['account'] == acc and data['id'] == bookID:                                         #search the loaned book that match the account and book id
            found = True                                                                            #book found
            duedate = data['duedate'].split(" ")
            datecount = date(int(duedate[2]), int(duedate[1]), int(duedate[0])) - date.today()      #calculate the overduedays
            days = str(datecount).split(" ")
            overdueDays = int(days[0]) * -1
            if overdueDays <= 5:
                overdueFee = overdueDays + 1
            else:
                overdueFee = 10
            return overdueFee
    if found == False:                                                                              #loaned book not found
        print("Account or book not found")

def member(acc):
    print(f"""Dear member {accName(acc)}, welcome to library
          What do you want to do with?
          1. View current loaned books
          2. Update profile information
          3. Search book catalogues
          4. Logout""")
    def memberChoice():
        choice = input(">>>")
        if choice == '1':
            loanedBookShow(acc)
            memberChoice()
        elif choice == '2':
            updateProfile(acc)
        elif choice == '3':
            bookListShow()
            memberChoice()
        elif choice == '4':
            end()
        else:
            print("unknown command")
            memberChoice()
    memberChoice()

def librarian(acc):
    print(f"""Dear librarian {accName(acc)}, welcome to library
          What do you want to do with?
          1. Add a new book
          2. View all books
          3. Search for book
          4. Edit book information
          5. Remove a book
          6. Register to borrow book
          7. Return book
          8. Logout""")
    def librarianChoice():
        choice = input(">>>")
        if choice == '1':
            bookAdd()
            librarianChoice()
        elif choice == '2':
            bookListShow()
            librarianChoice()
        elif choice == '3':
            search = input("Enter the book id or name you want to search:")
            bookListSearch(search)
            librarianChoice()
        elif choice == '4':
            bookListShow()
            bookEdit()
            librarian(acc)
        elif choice == '5':
            bookListShow()
            bookRemove()
            librarianChoice()
        elif choice == '6':
            useracc = input("Borrower Account ID:")
            bookID = input("BookID:")
            loanTime = int(input("Loan Time (days):"))              #how many days loaned
            if loanedBookOverdue(useracc) == True:
                print("The user have an overdue book")
            elif loanedBookCount(useracc) >= 5:
                print("The user have maximum loaned books")
            else:
                borrowBook(useracc, bookID, loanTime)
            librarianChoice()
        elif choice == '7':
            useracc = input("Borrower Account ID:")
            bookID = input("BookID:")
            if loanedBookOverdue(useracc) == True:
                print(f"The user have an overdue book with fee RM{loanedBookOverdueCount(useracc, bookID):.2f}")
                paid = input("Did the user pay?(Y/N)")              #member need to pay the overdue fee before return book
                if paid.upper() == "Y":
                    loanedBookRemove(useracc, bookID)
                    librarian(acc)
                else:
                    print("Return failed due to unpaid overdue fee")
                    librarian(acc)
            else:
                loanedBookRemove(useracc, bookID)
                librarian(acc)
        elif choice == '8':
            end()
        else:
            print("Unknown command")
            librarianChoice()
    librarianChoice()

def admin(acc):
    print(f"""Dear admin {accName(acc)}, welcome to library
          What do you want to do with
          1. Member Information Management
          2. Librarian Information Management
          3. Logout""")
    def adminChoice():
        choice = input(">>>")
        if choice == '1':
            def memberManagement():
                print("""Member Information Management:
                    1. Add new member
                    2. View all member
                    3. Search member
                    4. Edit member
                    5. Remove member
                    6. Back""")
                def memberManagementChoice():
                    choice = input(">>>")
                    if choice == '1':
                        accAdd("0")
                        memberManagement()
                    if choice == '2':
                        accListShow("0")
                        memberManagementChoice()
                    if choice == '3':
                        print("Member Account Search")
                        accID = input("Account ID:")
                        print("Account searching...")
                        accListSearch(accID, "0")
                        memberManagementChoice()
                    if choice == '4':
                        print("Member Account Edit")
                        accID = input("Account ID:")
                        accEdit(accID, "0")
                        memberManagement()
                    if choice == '5':
                        print("Member Account Remove")
                        accID = input("Account ID:")
                        accRemove(accID, "0")
                        memberManagementChoice()
                    if choice == '6':
                        admin(acc)
                    else:
                        print("Unknown command")
                        memberManagementChoice()
                memberManagementChoice()
            memberManagement()
        elif choice == '2':
            def librarianManagement():
                print("""Librarian Information Management:
                    1. Add new librarian
                    2. View all librarian
                    3. Search librarian
                    4. Edit librarian
                    5. Remove librarian
                    6. Back""")
                def librarianManagementChoice():
                    choice = input(">>>")
                    if choice == '1':
                        accAdd("1")
                        librarianManagement()
                    if choice == '2':
                        accListShow("1")
                        librarianManagementChoice()
                    if choice == '3':
                        print("Librarian Account Search")
                        accID = input("Account ID:")
                        print("Account Searching...")
                        accListSearch(accID, "1")
                        librarianManagementChoice()
                    if choice == '4':
                        print("Librarian Account Edit")
                        accID = input("Account ID:")
                        accEdit(accID, "1")
                        librarianManagement()
                    if choice == '5':
                        print("Librarian Account Remove")
                        accID = input("Account ID:")
                        accRemove(accID, "1")
                        librarianManagementChoice()
                    if choice == '6':
                        admin(acc)
                    else:
                        print("Unknown command")
                        librarianManagementChoice()
                librarianManagementChoice()
            librarianManagement()
        elif choice == '3':
            end()
        else:
            print("Unknown command")
            admin(acc)
    adminChoice()

if __name__ == "__main__":
    print("-"*32 + "\nWelcome to Library\n" + "-"*32)
    accLogin()