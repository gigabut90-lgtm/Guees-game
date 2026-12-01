import random

value = random.randint(1,10)
guess = int(input("Enter your guess: "))
while value != guess:
    
  
        
    if guess>value:
        print("Value too high")
        guess = int(input("Enter your guess: "))
        
    elif guess<value:
        print("Value too low")
        guess = int(input("Enter your guess: "))

print("value guessed corret")