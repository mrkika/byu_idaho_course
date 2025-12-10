"""
Program: Mad Libs Sentence Game 
Author: KodeNomad
Date: 7th Dec. 2025
"""

# MAD LIBS: Clever Stories
# DEFINITION
# Adjective: A word that describes a noun (a person, place, or thing).
# Verb: A word that shows an action or state of being.
# Exclamation (Interjection): A word that shows strong emotion or feeling.

adjective = input("Enter Adjective: ")
animal = input("Enter Name of Animal: ")
verb1 = input("Enter 1st Verb: ")
verb2 = input("Enter 2nd Verb: ")
verb3 = input("Enter 3rd Verb: ")
exclamation = input("Enter Exclamation Remark: ")

print("Your story is:")
print(f"""The other day, I was really in trouble. It all started when I saw a very 
{adjective} {animal.title()} {verb1} down the hallway. {exclamation.capitalize()}! I yelled. But all 
I could think to do was to {verb2} over and over. Miraculously, 
that caused it to stop, but not before it tried to {verb3} 
right in front of my family.""")