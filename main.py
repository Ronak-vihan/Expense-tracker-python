# Expense Tracker Project

expenses_list = [] # list of expenses in form of dictonary
print("Welcome to Expense Tracker ")

while True: 
    print("\n===Menu===")
    print("1. Add Expenses")
    print("2. Add View All Expenses")
    print("3. View Total Amount")
    print("4. Exit")
    
    choice = int(input("Please Enter Your Choice : "))
    
# 1. ADD EXPENSE
    if(choice == 1):
        date= input("Enter date (DD-MM-YYYY)")
        category = input("Enter category (Food, Cloths, Vehicle, Books):")
        description= input("Enter description: ")
        amount= float(input("Enter amount: "))
        
        expense= {
            "date" : date,
            "category": category,
            "description": description,
            "amount": amount 
        }
        
        expenses_list.append(expense)
        print("Expenses added succesfully")

# 2. VIEW ALL EXPENSES
    elif(choice == 2):
        if(len(expenses_list)==0):
            print("No Expenses added yet.")
        else:
            print("\n==== ALL EXPENSES======")
            count= 1
            for expense in expenses_list:
                print(
                    f"{count}. Date: {expense['date']}, "
                    f"Category: {expense['category']}, "
                    f"Description: {expense['description']}, "
                    f"Amount: {expense['amount']}"
                )
                count += 1
        
# 3. VIEW TOTAL AMOUNT
    elif(choice == 3):
        total= 0
        for expense in expenses_list:
            total += expense["amount"]
        print(f"\n Total Expense Amount : {total}")
        

# 4. EXIT
    elif(choice == 4):
        print("Thankyou for using Expense Tracker!")
        break
    
# INVALID CHOICE
    else:
        print("INVALID CHOICE. Please try again")
        
        
        
        
    