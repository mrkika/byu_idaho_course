"""
Program: ID_Generator
Author: KodeNomad
Date: 7th Dec. 2025
"""

# ask user for information
first_name = input("Enter your First Name: ")
last_name = input("Enter your Last Name: ")
email = input("Enter your Email Address: ")
phone_number = input("Enter Phone Number: ")
job_title = input("What is your Job Title? ")
id_number = input("Enter ID Number: ")

print("----------------------------------------------------")
print(f"{last_name.upper()}, {first_name.title()}")
print(job_title.title())
print(f"ID: {id_number}")
print()
print(email.lower())
print(phone_number)
print("----------------------------------------------------")