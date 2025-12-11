"""
Program: Meal Price Calculator 
Author: KodeNomad
Date: 11th Dec. 2025
"""


# Ask for child and adult meal and number
child_meal = float(input("What is the price of a child's meal? "))
adult_meal = float(input("What is the price of an adult meal? "))
num_of_children = int(input("How many children are there? "))
num_of_adults = int(input("How many adults are there? "))

child_meal_total = child_meal * num_of_children
adult_meal_total = adult_meal * num_of_adults

subtotal = child_meal_total + adult_meal_total
print(f"Subtotal: ₦{subtotal:.2f}")

tax = float(input("What is the sales tax rate? "))
sales_tax = subtotal * tax / 100
total = subtotal + sales_tax

print(f"Sales Tax: ₦{sales_tax:.2f} \nTotal: ₦{total:.2f}")

pay_amount = float(input("What is the payment amount? "))
change = pay_amount - total

print(f"Change: ₦{change:.2f}")

