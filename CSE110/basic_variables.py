# This program asks user to enter their favorite color

while True:

    name = input("What is your name? ")
    age = int(input("How old are you? "))
    color = input("What is your Favorite Color? ")

    print(f"\nHello {name.title()}, you are {age} years old and your Favorite Color is \n{color.title()}!")

    again = input("\nDo you want to play again? (yes/no): ").strip().lower()
    if again != "yes":
        print("\nThanks for playing with me!")
        break