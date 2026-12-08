# Arguments:They are values passed on when we call a function.
def cube(number):
    return number*number*number
def divide(number):
    if number%3==0:
        print(cube(number))
    else :
        print(False)
divide(9)

# Positional arguments:Positional argument are matched to parameters purely by the order they are passed in.
# Example
# def profile (name,age):
#     print("My name is ",name,"My age is",age)
# profile(10000,"Paul")
# Docstring:It lets us write descriptions attached to a function.""""""__doc__
# Recursion:When a function calls itself to solve a smaller piece of the same code.
# Factorial:It is the product of all the positive integers from n to 1

# Tip, the waiter
# Outline:
# Let's create a function total_calc() that helps us calculate and print out the total amount paid at a restaurant. Given a bill amount and the percentage of the bill amount you decide to pay us a tip (tip_perc ), this function calculates the total amount you should pay.
# Step 1: Define a function total_calc(bill_amount, tip_perc) with two positional parameters.
# Step 2: Calculate the total by adding the tip percentage onto the bill amount.
# Step 3: Round the total to two decimal places using round().
# Step 4: Print the final total using an f-string.
# Step 5: Call total_calc(150, 20), passing the bill amount and tip percentage in that exact order.

# def total_calc(bill_amount,tip_perc):
#     total=bill_amount*(1+0.01*tip_perc)
#     total=round(total,2)
#     print(total)
# total_calc(1000,999)

# Factorial
# Outline:
# Write a program to find the factorial using recursive function
# Step 1: Define a function factorial(x) with a docstring describing what it calculates.
# Step 2: Write the base case: if x is 0 or 1, return 1 directly.
# Step 3: Write the recursive case: otherwise, return x multiplied by factorial(x-1).
# Step 4: Print factorial ._ doc __ to display the function's docstring.
# Step 5: Call factorial() on 0, 1, 2, 5, and 10, printing each result.

def factorial(x):
    """This is a recursive function to find the factorial of an integer"""
    if x==0 or x==1:
        return 1
    else : 
        return x*factorial(x-1)
print(factorial.__doc__)
print(factorial(5))
print(factorial(2))
print(factorial(4))
