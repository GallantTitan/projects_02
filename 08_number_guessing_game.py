import random

ran_no = random.randint(1,100)
max_choice = 0
won = 0
lost = 0

print(f"\nYou have 10 choices...")

while max_choice<10:
    max_choice += 1
    try:
        user_no = int(input("\nEnter your number: "))
    except ValueError:
        print("Enter Correct Value...")
        continue
    print()
    if(user_no==ran_no and max_choice<=10):
        print(f"You guessed correct number {ran_no} in {max_choice} choices")
        won = 1
        break
    elif(user_no>ran_no and 10>max_choice>0):
        print("Hint: Try a lower number")
    elif(user_no<ran_no and 10>max_choice>0):
        print("Hint: Try a higher number")
    else:
        print("You lost")
        lost = 1
        break

    print(f"Choices remaining: {10-max_choice}")


with open("Score Board.txt", "r+") as scr:
    scr.seek(20)
    x_total = int(scr.readline()) + 1
    scr.seek(20)
    scr.write(f"{x_total:03}")
    
    scr.seek(35)
    x_won = int(scr.readline()) + won
    scr.seek(35)
    scr.write(f"{x_won:03}")

    scr.seek(51)
    x_lost = int(scr.readline()) + lost
    scr.seek(51)
    scr.write(f"{x_lost:03}")