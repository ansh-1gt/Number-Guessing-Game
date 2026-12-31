import random 
lowest_number = 1
highest_number = 100
answer = random.randint(lowest_number,highest_number)
guess = 0

print("-----Welcome to Number Guessing Game-----")
print("\n    Select A Number Between 1 and 100")
while True:
    num = input("Guess The Number(1-100): ")

    if num.isdigit():
        num = int(num)
        guess += 1

        if num < lowest_number or num > highest_number:
            print("Number is out of range")
            print("Select A Number Between 1 and 100")
        elif num < answer:
            print("Too Low! Try Again")
        elif num > answer:
            print("Too High! Try Again")
        else: 
            print("CORRECT! The Answer was : ",answer)
            print("Number of Guesses: ",guess)
            break

    else:
        print("Invalid Number")
        print("Select A Number Between 1 and 100")