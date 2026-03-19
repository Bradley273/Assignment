# -*- coding: utf-8 -*-
"""
Created on Thu Mar 19 15:34:43 2026

@author: peter
"""

#Exercises 1-8

#1 Output = 20

#2 Output = 18

#3 Output = only Atlantic, Pcific and Antarctic

#4 Ouptut = 6, 8, 10, 12

#5 Output = 5, 6, 7

#6 Output = 10, 9, 8, 7, 6, 5, 4, 3, 2, 1,

#7 Output = (3), (20) 

#8 Ouptut = 4

#Exercises 9-10

"""
for num in range(1, 10, 2):
    print(num)
    num += 2
"""
#WILL COME BACK TO IT
"""
total = int(input("Enter a number: "))
num = int(input("Enter a number: "))
total = total + num
num = int(input("Enter a number: "))
total = total + num
print(total)
"""
#Exercises 11-14 determine output displayed

#11 First Output = "This sentence contains five words"
#11 Second Output = "This sentence contains six different words"

#12 Ouput = Hearth, Damith

#13 Output Largest Number: 8, Length: 4, Total: 17

#14 When in the course of human events

#15-17 Identify all errors

#15 the index is out of the range of the tuple as indexing 
#begins with 0 until 3 in this case

#16 all the values in the list are not strings

#17 num = 1 is inside the wile loop so will always be 
#reset to 1. There is also no colon after While

#LABORATORY

#1.
"""
c = 10

while c <=30:
    f = (9/5 * c) +32
    print(c, ">", f)
    c +=5
"""
#2.
"""
phrase = input("Enter a Phrase:" )
vowelcnt=0

for char in phrase:
    if char in "aeiouAEIOU":
        vowelcnt +=1
        
print("Vowels: ",vowelcnt)
"""
#Case Study Part A

movies = {
    "Dune": 12.5,
    "Barbie": 11.0,
    "Oppenheimer": 13.0,
    "Spirited Away": 10.0
}

purchases = []  # list of (title, qty, price_each)
subtotal = 0

while True:
    title = input("Enter movie title (or 'done' to finish): ")
    
    if title == "done":
        break
    if title not in movies:
        print("Movie not avaliable. options: ", list(movies.keys()))
        continue
    try:
        qty = int(input("Enter Ammount: "))
    except ValueError:
        print("Please enter a valid number")
        continue
    price_each = movies[title]
    purchases.append((title, qty, price_each))
    
    subtotal += qty * price_each
    
print(" Receipt ")
total = 0

for title, qty, price_each in purchases:
    line_total = qty * price_each
    total += line_total
    print(f"{title} x{qty} ${price_each:.2f} = ${line_total:.2f}")
    
print("Total: ",subtotal)

tickets_by_movie = {}
revenue_by_movie = {}

for title, qty, price_each in purchases:

    if title in tickets_by_movie:
        tickets_by_movie[title] += qty
    else:
        tickets_by_movie[title] = qty

    if title in revenue_by_movie:
        revenue_by_movie[title] += qty * price_each
    else:
        revenue_by_movie[title] = qty * price_each

print(" Sales Summary ")
for title in tickets_by_movie:
    print(f"{title}: {tickets_by_movie[title]} tickets, ${revenue_by_movie[title]:.2f}")
    




    










