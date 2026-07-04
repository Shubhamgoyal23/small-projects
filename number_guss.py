# number guessing game

import random
num  = random.randint(1,10)
chances = 5

a = 1
reward = 40
while a<=chances:
    guess = int(input("Guess The Number: "))
    if guess == num:
        print("You Guess Right, reward=",reward)
        break
    else:
        print("NO! Try Again")
        reward = reward-10
    a += 1
else:
    print("You Looose!, The number was",num)

    
