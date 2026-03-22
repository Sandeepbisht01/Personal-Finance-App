# expense tracer project

expense = [] # list o expenses in from of dictionary.
print("welcome to expenses tracer : ")

while True :
    print ("====menu====")
    print("1. add expenses")
    print("2 .view all expenses")
    print("3 .view total kahrcha")
    print("4.exit")
    
    choice =int(input(" plese enter your choice:"))

# add expense 
    if(choice==1):
        date= input(" kis date par kharcha kiya tha ?")
        category=input("kis type ka khrcha kiya ?(food ,travel, books,cloths)")
        description=input("Aur deatial dedo:")
        amount=float(input("enter tha amount:"))

        expenses= {
            "date": date,
            "category":category,
            "description": description,
            "amount":amount
        
        }

        expense.append(expenses)
        print("\n done bro . expenses is added succesfully")

# 2.view all expenseslist
    elif (choice==2):
        if(len(expense)==0):
            print("no expenses added . pls phle karcha kro.")

    else:
        print("====ye apka sara expenses======")
        count=1
        for eachkhrcha in expense:
            print(f"khrcha number {count} {eachkhrcha["date"]} ,{eachkhrcha["category"]},{eachkhrcha["description"]},{eachkhrcha["amout"]}")
            count=count+1

#3. view total spending
    if(choice==3):
       total= 0
       for eachkrcha in expense:
         total = total + eachkhrcha["amount"]
         print("\n TOTAL KHRCHA= ", total)

    

#4. Exit
    if(choice == 4):
       print("dhanywad apne hamra  system use kiya")
       break

    else:
        print("invalid choice .try again")


