"""
Program Name: Unit_5_Participation
Author: Zachary Ostheimer
Purpose:
Keeps track and  stores  pizza  toppings enter

Starter Code:
No starter code was used.

Date: 2026-02-29

"""

active = True
#flag controls the while loop
 
toppings = []
#list to store all the toppings the user enters
 
while active:
    topping = input("Enter a pizza topping (or 'quit' to stop): ")
    #ask the user for a topping
 
    if topping == "quit":
        active = False
        #set the flag to False to exit the loop
        continue
 
    if not topping.isalpha():
        print("Please enter a valid topping using letters only.")
        continue
 
    toppings.append(topping)
    #add the valid topping to the list
    print(f"I'll add {topping} to your pizza!")
 
print("\nHere are the toppings for your pizza:")
for topping in toppings:
    print(f"- {topping}")
    #print each topping from the list