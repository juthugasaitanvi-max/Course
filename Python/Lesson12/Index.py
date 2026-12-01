# Functions:Function is a reusable block of code that does 1 specific job.
# Types of functions: Built-in function(Functions that are created by python) and user-defined function(Functions that the user creates).
# How we define a function:We use the def keyword then function name , parentheses()and a colon:
# Arguments:They are the values we passed when calling a function.They differ from usage to usage.
# Parameters:They are the names given inside the parentheses when the function is created.
# Calling a function:We write its name followed by parentheses.
# Return keyword:It sends a result back from the function so u can store or reuse it.
# Example:
def calculate_area(length,breadth):
    return length*breadth
Result=calculate_area(2,8)
print(Result)

# My Lemonade Stand Calculator
# Outline:
# A Lemonade Stand Calculator that greets every customer, calculates the total cost and change due using functions with arguments and return statements, and prints a personalized thank you message alongside the final receipt.
# Step 1: Define and call greet_customer() to welcome every customer to the stand.
# Step 2: Ask for the price per cup and the number of cups sold.
# Step 3: Define and call calculate_total() to return the total cost using arguments.
# Step 4: Round the total using the built-in round() function and print it.
# Step 5: Define and call calculate_change() to return the change due.
# Step 6: Define and call thank_you_message() to return a personalized closing line.
# Step 7: Print the final lemonade stand receipt with every calculated value.

def greet_customer():
    print("Welcome to my Lemonade stand")
greet_customer()

price_per_cup=int(input("What is the price per cup??? "))
cups_sold=int(input("What are the number of cups sold??? "))

def calculate_total(price,cups):
    return price*cups
Result=calculate_total(price_per_cup,cups_sold)
print("Total cost:",Result)

amount=int(input("Enter the amount paid by you!!! "))
def calculate_change(paid,total):
    return paid-total
change=calculate_change(amount,Result)

def thank_you_message():
    print("Bye bye tata Get out")

print("price per cup",price_per_cup)
print("cups sold",cups_sold)
print("Total cost:",Result)
print("amount paid by the user", amount)
print("change due",change)