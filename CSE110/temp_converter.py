"""
Program: Temperature Converter 
Author: KodeNomad
Date: 9th Dec. 2025
"""

# Formulas
    # Celsius to Fahrenheit = F = (C * 9/5) + 32

C = float(input("Enter Temp. in Celcius: "))
new_temp = (C * 9/5) + 32

print(f"Your Temperature in Fahrenheit = {new_temp:.2f}°F")

    # Fahrenheit to Celsius = C = (F - 32) * 5/9

F = float(input("Enter Temp. in Fahrenheit: "))
new_temp2 = (F - 32) * 5/9

print(f"Your Temperature in Celsius = {new_temp2:.2f}°C")
