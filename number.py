import random
best_attempt = None
replay_or_not = "yes"
while replay_or_not == "yes":
    t = 0 
    print("Choose the difficulty level: ")
    print(" 1.Easy")
    print(" 2.Medium")
    print(" 3.Hard")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        number = random.randint(1, 100)
        print("Guess the correct number selected between 1 and 100:")
    elif choice == 2:
        number = random.randint(1, 200)
        print("Guess the correct number selected between 1 and 200:")
    elif choice == 3:
        number = random.randint(1, 500)
        print("Guess the correct number selected between 1 and 500:")
    else:
        print("Invalid option!")
        continue

    while True:
        g_no=int(input(" Enter a number to guess: "))
        t += 1
        if g_no==number:
            print(" Hurray!! You got it right!!")
            break
        elif g_no>number:
            print(" Please enter a smaller number...")
        else:
            print(" Please enter a greater number...")

    print(" No. of turns you had attempted:", t)

    if best_attempt is None or t<best_attempt:
        best_attempt=t
        print("Ohooo!! New best attempt:", best_attempt)
    else:
        print("Best attempt so far:", best_attempt)

    replay_or_not = input("Do you want to replay? (yes/no): ").lower()
    
print("Thanks for playing...")
