# -*- coding: utf-8 -*-
"""
Created on Thu Mar 12 15:33:16 2026

@author: peter

"""
"""
#remove to test

print("Welcome to my coffee shop!")
ordering = "y"

i=1

while i==1:
    
    
    ordering = input("Would you like to buy some coffee? (y/n) ")
    
    if ordering == "y":
        customer_name = input("What is your name? ")
        print("Hello, " + customer_name + "! Let's order some coffee.")
        
        price_coffee = 3.50
        price_latte = 4.00
        price_espresso = 4.25
        price_hot_chocolate = 3.50
        
        print("Coffee: $" + str(price_coffee))
        print("Latte: $" + str(price_latte))
        print("Espresso: $" + str(price_espresso))
        print("Hot Chocolate: $" + str(price_hot_chocolate))
        
        menu_items = ["coffee", "latte", "espresso", "hot chocolate", "coca-cola"]
        print("Our menu:", menu_items)
        
        choice = input("What would you like to order? (coffee/latte): ")
        
        if choice == "coffee":
            cost = price_coffee
        elif choice == "latte":
            cost = price_latte
        elif choice == "espresso":
            cost = price_espresso
        elif choice == "hot chocolate":
            cost = price_hot_chocolate
        else:
            print("Sorry, we do not have that.")
            cost = 0
                        
        quantity = int(input("How many cups would you like? "))

        total_cost = cost * quantity

        if quantity > 1:
            print("You get a discount of $1.00")
            total_cost -= 1.00
    
        ifstudent = input("Are you a student? (y/n) ")

        if ifstudent == "y":
            total_cost = total_cost/10*9
            print("You get a 10% discount!")
        else:
            print("Sorry, you dont get a discount")
        
        
        print("Your total is: $" + str(total_cost))
        print("Thank you, " + customer_name + "! Please come again.")
    
    elif ordering == "n":
        print("No worries, thank you for stopping by!")
        break

#remove to test
"""
#Quiz section
"""
num = 468 + 751
print(num)

print("How are you?")

print(8 / 3, 4 * 7, 9 + 13, 2 ** 5, 6 * (3 + 2))
#ouput

size = 77

x = 5
y = 7
print(abs(x - y) - 10)
print(int(x ** 2) + 1.4)
print(round(y + 3.14159, 2))
#output

a = 31
b = 7
print(a // b, a % b)
#output

total_minutes = 250

hours = total_minutes // 60
minutes = total_minutes % 60

print("Hours:", hours)
print("Minutes:", minutes)

str1 = "it is what it is"
print(str1.find("is"), str1.rfind("it"), str1[-9:-7])
#output

str1 = "it is what it is"
print(str1[-9:])
#output
"""
a = 1
b = 1.5
#true or false

3 * a == 2 * b
#13 = true
(a < b) or (b < a)
#14 = fase
not (a < b) or not (a < (b - a))
#15 = true
((a == b) or not (b < a)) and ((a < b) or (b == a + 1))
#16 = false

'Ab' == 'ab'
#17 = false
'Harry' < 'harry'
#18 = false
not (('B' == 'b') or ("Big" < "big"))
#19 true
isinstance(32, float)
#20 false
isinstance(32, int)
#21 trues
"yt" in "Python"
#22
"knight".startswith('n')
#23 false
True or False
#24 true
True and False
#25 false
not True
#26 false 


 


    
