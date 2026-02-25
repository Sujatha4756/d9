#square root
#factorial
#power
#sin_trignometry
#log-base10-log10()

import math
def squareroot():
    num = int(input("Enter your number: "))
    print(f"squareroot of {num} is {math.sqrt(num)}")

def factorial():
    num = int(input("Enter your number: "))
    print(f"factorial of {num} is {math.factorial(num)}")

def sine():
    num = int(input("Enter your number: "))
    print(f"sin of {num} is {math.sin(math.radians(num))}")

operators ={
    1:squareroot,
    2:factorial,
    3:sine
}
print("""
      1.squareroot
      2.factorial
      3.sine""")
choice = int(input("Make Your Choice: "))
operation = operators.get(choice)
if operation:
    operation()
else:
    print("Invalid Choice")


#Rolling a dice 10000 times
#Storing all the outputs in a list
#what is the probability of getting each side from those 10000 rolls

import random
from collections import Counter

numbers = [1,2,3,4,5,6]
rolls = []
for roll in range(10000):
    rolls.append(random.choice(numbers))
print(Counter(rolls))

count = Counter(rolls)
for face in range(1,7):
    probability = (count[face]/10000)*100
    print(f"probability of face {face} is {probability}%")
print(Counter(rolls))