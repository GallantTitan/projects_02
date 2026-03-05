import random

ran_no = random.randint(1,100)
max_choice = 0

print(f"You have 10 choices...")

while True:
    max_choice += 1
    user_no = int(input("\nEnter your number: "))
    if(user_no==ran_no and max_choice<=10):
        print(f"You guessed correct number {ran_no} in {max_choice} choices")
        break
    elif(user_no>ran_no and 10>max_choice>0):
        print("Hint: Try a lower number")
    elif(user_no<ran_no and 10>max_choice>0):
        print("Hint: Try a higher number")
    else:
        print("You lost")
        break

    print(f"Choices remaining: {10-max_choice}")
