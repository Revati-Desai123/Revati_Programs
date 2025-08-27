import random
import time

Words = ["Coffee", "Lighthouse", "Paranthesis", "Alphabet", "Silver", "Python" ]
word = random.choice(Words)
guessed = ""
tries = 5

print("Welcome to Hangman!")
time.sleep(2)
print("Beginning in...")
time.sleep(1)

for number in range(1,4):
    print(number, (number)* ".")

while tries>0 :
    