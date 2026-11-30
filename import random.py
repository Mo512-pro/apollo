import random

again = "yes"
number = random.randint(1, 100)

while True:
    guess = int(input("enter your guess: "))

    if guess == number:
        print("congraulations! you guess right ")
        again = input("Do you want to play again? (yes/no): ")

        if again.lower() == "yes":
            number = random.randint(1, 100)
            print("Guess the number between 1 and 100. ")
        else:
            print("thanks for playing!")
            break 
    if abs(guess - number) <= 10:
        print("you are close!")
    elif abs(guess - number)  > 10:
        print("you are far.")  

    print("try again.")    


         
