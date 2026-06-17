import random
print("Welcome to the guessing game!")
print("Try to guess the number I am thinking of between 1 and 100.")

num=random.randint(1,100)
guess=-1
while guess!=num:
    guess_str=input("Enter your guess:")
    guess=int(guess_str)
    if guess>num-10 and guess<num+10:
        print("Hot")
    else:
        print("Cold")
print(f"Congratulations you guessed the number {num} correctly!")