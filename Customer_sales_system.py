import csv

def printMenu():
    print('''
          Customer and Sales System\n
          1. Enter Customer Information\n
          2. Generate Customer data file\n
          3. Report on total Sales (Not done in this part)\n
          4. Check for fraud in sales data (Not done in this part)\n
          9. Quit\n
          Enter menu option (1-9)
          ''')

def enterCustomerInfo():
    # Name for the file
    csv_filename = "customers_data.csv"

    try:
        check = open(csv_filename,"r")
        check.close()

        file = open(csv_filename,"a")
    except FileNotFoundError:
        file = open(csv_filename, "w")
        file.write("CustomerID,FirstName,LastName,City,PostalCode,CreditCard\n")
    
    #Customer info input
    first = input("Enter First name: ")
    last = input("Enter Last name: ")
    city = input("Enter city: ")
   
    #Validation if the postalcode exists or not 
    postal = input("Enter your postal code: ")
    while validatePostalCode(postal) == False:
        print("Invalid postal, try again.")
        postal = input("Enter postal code again: ")
   
   
    #Validation to make sure the card entered is correct or not
    card_number = input("Enter card number: ")
    while validateCreditCard(card_number) == False:
        print("Invalid card, try again.")
        card_number = input("Enter Card number again: ")
   
   
    #Reading count to create a unique customer ID 
    try:
        count_text = open("customer_count.txt", "r")
        number = count_text.read()
        count_text.close()
    except FileNotFoundError:
        count_text = open("customer_count.txt", "w")
        count_text.write("0")
        count_text.close()
        number = "0"

   
   
    #Saves the new count and will add a number for the next one entered 
    count = int(number) + 1
    count_text = open("customer_count.txt", "w")
    count_text.write(str(count))
    count_text.close()
    
    
    # Generating Customer ID 
    custID = str(count) + first[:2].lower() + last[:2].lower()

    #Write it down on the CSV file 
    file.write(custID + "," + first + "," + last + "," + city + "," + postal + "," + card_number + "\n")
    file.close()

    print("\nCustomer Added Successfully!")
    print("Customer ID:", custID)
    print("Saved to:", csv_filename)


# Takes postal code as input, if first 3 characters are a valid postal code returns True
def validatePostalCode(postal_code):
    postal_code = postal_code[:3]
    postal_code = postal_code.upper()
    with open("postal_codes.csv", "r") as csv_file:
        csv_reader = csv.reader(csv_file, delimiter="|")
        for line in csv_reader:
            if line[0] == postal_code:
                return True
        return False

# Takes a credit card number as input, returns False when card number is invalid
def validateCreditCard(card_input):
    try:
        card_input = int(card_input)
    except ValueError:
        return False
    card_input = str(card_input)
    if len(card_input) < 9 or len(card_input) > 17:
        return False
    else:
        reverse_card = ""
        for character in card_input:
            reverse_card = character + reverse_card
        check_digit = int(reverse_card[0])
        total = 0
        reverse_card = reverse_card[1:]
        for i in range(len(reverse_card)):
            if i % 2 == 0:
                tempValue = 2*(int(reverse_card[i]))
                if tempValue > 9:
                    total = total + int(str(tempValue)[0]) + int(str(tempValue)[1])
                else:
                    total = total + tempValue
            else:
                total = total + int(reverse_card[i])
        total = total + check_digit
        if total % 10 == 0:
            return True
        else:
            return False

# Prints csv file with customer info if it exists
def generateCustomerDataFile():
    try:
        with open("customers_data.csv", "r") as csv_file:
            csv_reader = csv.reader(csv_file)
            for line in csv_reader:
                print(line)
    except FileNotFoundError:
        print("No data Inputed Yet.")

####################################################################
#       ADDITIONAL METHODS MAY BE ADDED BELOW IF NECESSARY         #
####################################################################




####################################################################
#                            MAIN PROGRAM                          #
#           DO NOT EDIT ANY CODE EXCEPT WHERE INDICATED            #
####################################################################

# Do not edit any of these variables
userInput = ""
enterCustomerOption = "1"
generateCustomerOption = "2"
exitCondition = "9"

# More variables for the main may be declared in the space below


while userInput != exitCondition:
    printMenu()                 # Printing out the main menu
    userInput = input();        # User selection from the menu

    if userInput == enterCustomerOption:
        # Only the line below may be editted based on the parameter list and how you design the method return
        # Any necessary variables may be added to this if section, but nowhere else in the code
        enterCustomerInfo()

    elif userInput == generateCustomerOption: 
        # Only the line below may be editted based on the parameter list and how you design the method return
        generateCustomerDataFile()
    
    elif userInput == "3" or userInput == "4":
        print("Still Under Construction")
        print("Please type in a different option (A number from 1-9)")

    elif userInput != exitCondition:
        print("Please type in a valid option (A number from 1-9)")

#Exits once the user types 
print("Program Terminated")