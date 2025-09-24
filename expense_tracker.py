class NegativeAmountError(Exception):

    pass

class Expense_tracker:

    def view_categories(self,categories:list):

        print("\nAvailable Categories are : \n")

        for i in categories:

            print(f"{i}  {categories[i]}")

    def add_expense(self):
        
        while(True):

            try:
                category = int(input("\nChoose the category of expense(enter corresponding number) : "))
                
                if category not in categories:

                    print("\nInvalid Input")

                else:

                    break
            except ValueError:

                print("\nThe input is invalid..please input a number(number correspondong to the category),not a text\n")

        while(category not in categories):

            print("Please input a valid category")

            category = int(input("\nChoose the category of expense(enter corresponding number) : "))


        while(True):
        
            try:

                amount = float(input("\nEnter the amount spend : "))

                if amount < 0:

                    raise NegativeAmountError()
                
                break
        
            except NegativeAmountError:
        
                    print("\nNegative amount is invalid")

        
            except ValueError:

                    print("\nThe value is invalid")

        


        note = input("\nEnter the note : ")

        expense.append({"amount":amount,"category":categories[category],"note":note})

    
        
        print("\nExpense added successfully!")



    def view_expense(self):
        
        if not expense:

            print("\nNo expenses are added yet..")

            return 
        
       
        print()

        print(f"{'Category':<30} {'Amount':<10} {'Note'}")

        print("-" * 55)

        for exp in expense:

            print(f"{exp['category']:<30} {exp['amount']:<10} {exp['note']}")
        
        
    def expense_summary(self):

        if not expense:

            print("\nNo expenses are added yet..\n\nTo view summary of expenses,do add them first please")

            return

        total_expenses = 0

        expense_summary = {}

        food_and_groceries=dining_out=transportation_expense=Housing_expense=bills_and_subscription=health_and_fitness=shopping_expense=education_and_learning=entertainment_and_leisure=personalcare_expense=savings_and_investments=gifts_and_donations=emergency_expenses= 0


        for i in expense:

            
            if i["category"] == "Food and Groceries":

                food_and_groceries += i["amount"]

                expense_summary["food_and_groceries"] = food_and_groceries

                total_expenses += i["amount"]


            elif i["category"] == "Dining Out":

                dining_out += i["amount"]

                expense_summary["dining_out"] = dining_out

                total_expenses += i["amount"]


            elif i["category"] == "Transportation":

                transportation_expense += i["amount"]

                expense_summary["transportation_expense"] = transportation_expense

                total_expenses += i["amount"]


            elif i["category"] == "Housing expense":

                Housing_expense += i["amount"]

                expense_summary["Housing_expense"] = Housing_expense

                total_expenses += i["amount"]


            elif i["category"] == "Bills and Subscription":

                bills_and_subscription += i["amount"]

                expense_summary["bills_and_subscription"] = bills_and_subscription

                total_expenses += i["amount"]


            elif i["category"] == "Health and Fitness":

                health_and_fitness += i["amount"]

                expense_summary["health_and_fitness"] = health_and_fitness

                total_expenses += i["amount"]


            elif i["category"] == "Shopping":

                shopping_expense += i["amount"]

                expense_summary["shopping"] = shopping_expense

                total_expenses += i["amount"]


            elif i["category"] == "Education and Learning":

                education_and_learning += i["amount"]

                expense_summary["education_and_learning"] = education_and_learning

                total_expenses += i["amount"]


            elif i["category"] == "Entertainment and Leisure":

                entertainment_and_leisure += i["amount"]

                expense_summary["entertainment_and_leisure"] = entertainment_and_leisure

                total_expenses += i["amount"]


            elif i["category"] == "Personal Care":

                personalcare_expense += i["amount"]

                expense_summary["personalcare_expense"] = personalcare_expense

                total_expenses += i["amount"]

            elif i["category"] == "Savings and Investments":

                savings_and_investments += i["amount"]

                expense_summary["savings_and_investments"] = savings_and_investments

                total_expenses += i["amount"]

                

            elif i["category"] == "Gifts and Donations":

                gifts_and_donations += i["amount"]

                expense_summary["gifts_and_donations"] = gifts_and_donations

                total_expenses += i["amount"]

                

            elif i["category"] == "Emergency":

                emergency_expenses += i["amount"]

                expense_summary["emergency_expenses"] = emergency_expenses

                total_expenses += i["amount"]

                

       

        expense_summary_order = sorted(expense_summary.items(),key=lambda x:x[1],reverse=True)

        max_width = max(len(category) for category,_ in expense_summary_order) + 2

        print("\n\n\t  Total Expense Summary (sorted by highest expense)\n")

        print(f"\t  ------------------------------------------------")

        for category, amount in expense_summary_order:

            if amount != 0:

                print(f"\n\t\t{category:<{max_width}} : Rs.{amount:,.2f}")


        print("\n\n(Note : Other expenses that are not displayed above  = Rs.0)")

        print("---------------------------------------------------------------")

        print(f"\n\n\t\tTOTAL EXPENSE = Rs.{total_expenses:,.2f}")

        print("\t\t=============================")



categories = {1:"Food and Groceries",2:"Dining Out",3:"Transportation",4:"Housing expense",5:"Bills and Subscription",6:"Health and Fitness",7:"Shopping",8:"Education and Learning",9:"Entertainment and Leisure",10:"Personal Care",11:"Savings and Investments",12:"Gifts and Donations",13:"Emergency"}

expense = []

obj1= Expense_tracker()

print("\nWelcome to the Expense Tracker")

print("=================================")

name = input("\nEnter your name (or press Enter to skip) : ")

if not name:

    name = "User"

print(f"\nHello {name},Let's get started... ")


print("\n\nPlease choose from the below options\n")

while(True):

        print("---------------")
        print("1.View all the expenses\n2.Add an expense\n3.Summary of the expenses\n4.exit")
        print("---------------")

        try:

            ch = int(input("\n\nEnter the option number : "))

        except ValueError:

            print("\nInvalid input..please enter a number between 1 and 4\n")

            continue

        obj1 = Expense_tracker()

        if ch == 1:

            obj1.view_expense()

        elif ch == 2:

            obj1.view_categories(categories)

            obj1.add_expense()

        elif ch == 3:

            obj1.expense_summary()

        elif ch == 4:

            print(f"\nThank you {name} for using the expense tracker...Have a great day")

            exit()

        else:

            print("\nPlease enter a valid input(a number between 1 and 4)..")

        print("\nWhat else do u want")

 
 






        