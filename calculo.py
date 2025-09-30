#guessing game
from random import randint
computer = randint(1, 10)
while True:
    guess = int(input('Im thinking of a number between 1 to 10, which number am I thinking? '))
    if guess == computer:
        print(f'You got it right! I was thinking of the number {computer}')
        break
    else:
        print('Wrong! Try again.')
print('Thank you for playing!')




    
    


    

