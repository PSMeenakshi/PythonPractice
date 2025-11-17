#Guess the number

import random

print('Enter your name?'), 
name = input()
print('Hello ' + name + ', I am thinking of a number between 1 and 20')
secretNumber = random.randint(1,20)
print('Take a guess')

for guessessTaken in range (1,7):
    guess = int(input())
    if guess < secretNumber:
        print('Your guess is too low')
    elif guess > secretNumber:
        print('Your guess is too high')
    else:
        break
    
if guess == secretNumber:
    print('Good Job ' + name + '! you took ' + str(guessessTaken) + ' number of guesses')
else:
    print('Nope, the number I was thinking was ' + str(secretNumber))
        

