expenses=[]

def add_expense(amount,category):
    expense={
        "amount" :amount,
        "category" :category
    }
    expenses.append(expense)

def display_expenses():
    if len(expenses)==0:
        print("No expenses recorded.")
        return
    else:
        print("----------------------")
        print("Expenses:")
        for expense in expenses:
            print("Amount:",expense["amount"])
            print("Category:",expense["category"])
            print("----------------------")

def update_expenses(index,amount,category):
    if index<0 or index>=len(expenses):
        print("Invalid index.")
        return
    expenses[index]["amount"]=amount
    expenses[index]["category"]=category
    print("Expense updated successfully.")

def delete_expense(index):
    if index<0 or index>=len(expenses):
        print("Invalid index.")
        return
    del expenses[index]
    print("Expense deleted successfully.")

def calculate_total_expenses():
    total=0
    for expense in expenses:
        total+=expense["amount"]
    return total

def calculate_expenses_by_category(category):
    total=0
    for expense in expenses:
        if expense["category"]==category:
            total+=expense["amount"]
    return total

choice='Y'
while choice.upper()=='Y':
    print("Expense Tracker Menu:")
    print("1. Add Expense")
    print("2. Display Expenses")
    print("3. Update Expense")
    print("4. Delete Expense")
    print("5. Calculate Total Expenses")
    print("6. Calculate Expenses by Category")
    print("7. Exit")

    option=int(input("Enter your choice (1-7): "))

    if option==1:
        amount=float(input("Enter expense amount: "))
        category=input("Enter expense category: ")
        add_expense(amount,category)
        print("Expense added successfully.")

    elif option==2:
        display_expenses()

    elif option==3:
        index=int(input("Enter the index of the expense to update: "))
        amount=float(input("Enter new expense amount: "))
        category=input("Enter new expense category: ")
        update_expenses(index,amount,category)

    elif option==4:
        index=int(input("Enter the index of the expense to delete: "))
        delete_expense(index)

    elif option==5:
        total=calculate_total_expenses()
        print("Total Expenses:",total)

    elif option==6:
        category=input("Enter the category to calculate expenses for: ")
        total=calculate_expenses_by_category(category)
        print("Total Expenses for category '{category}':",total)

    elif option==7:
        print("Exiting Expense Tracker.")
        break

    else:
        print("Invalid choice. Please try again.")

    choice=input("Do you want to continue? (Y/N): ")
