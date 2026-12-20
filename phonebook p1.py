import sys

# this function will be the first to run as soon as the main function executes
def initial_phonebook():
    rows, cols = int(input("Please enter initials number of contacts: ")), 5

    # We  are collecting the initial number of contacts the user wants to have in the
    # phonebook already. User may also enter 0 if he doesn't wish any.
    phone_book = []
    print(phone_book)
    for i in range (rows):
        print('\nEnter contact %d details in the following order (ONLY):'% (i+1))
        print('Note: *indicates mandatory fields')
        print('*****************************************************************')
        temp = []
        for j in range(cols):
            # we have taken the conditions for values of j only for the personized fields
            # such as name, number, e-mail id, dob, category etc
            if j == 0:
                temp.append(str(input("Enter name*:")))
                # we need to check if  the user has left the name empty
                #as its mentioned that name & number are mandatory fields.
                #so implement a condition to check as below.
                if temp[j] == '' or temp[j] == ' ':
                    sys.exit(
                        'name is a mandatory field. Process exiting due to blank field...'
                    )
                    # this will exit the process if a blank field is encountered.
            if j == 1:
                temp.append(int(input('Enter number*: ')))
                # We do not need to check if user has entered the number because int automaticallly
                # takes care of it. Int value cannot accept a blank as that counts as a string.
                # so process automatically exits without using the sys package.
            if j == 2:
                temp.append(str(input("Enter e-mail address:  ")))
                # even if this field is left as blank , None will take the blank's place
                if temp[j] == '' or temp[j] == ' ':
                    temp[j]= None

            if j == 3:
                temp.append(str(input('Enter date of birth(dd/n/yy):')))
                # whatever format the user enters dob in, it won't make a difference to the conpiler
                #Only while searching the user will have to enter query exactly the same way as 
                # he entered during the input  so ax to ensure accurater searches
                if temp[j] == '' or temp[j] == ' ':
                # even if this field is left blank, None will take the blank's place
                    temp[j] =None

            if j == 4:
                temp.append(
                    str(input('Enter date of birth(dd/m/yy): ')))
                    #whatever format the user anters dob in, it won't make a difference to the copiler
                    #Only while searching the user will have to enter query exactly the same way as 
                     # he entered during the input  so as to ensure accurate searches

                    if temp[j] == '' or temp[j] == ' ':
                    # even if this field is left blank, None will take the blank's place
                        temp[j] =None

        phone_book.append(temp)
        # By this step we are appending a list temp into a list phone book
        #that means phone book is a 2-d areay and temp is a i-D array
                