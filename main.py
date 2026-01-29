import random

print(" 🪨 ROCK - 📄 PAPER - ✂️ SCISSORS \n "
      " 👤 Player vs 🖥️ Computer \n "
      "\n 📋 Rules:  \n"
      "-> Choose: 🪨 Rock | 📄 Paper | ✂️ Scissors \n"
      "-> Rock vs Paper => 📄 Paper wins \n"
      "-> Rock vs Scissors => 🪨 Rock wins \n"
      "-> Paper vs Scissors => ✂️ Scissors wins \n"
      "GOOD LUCK! 🍀🫡 \n")

options = ["Rock", "Paper", "Scissors"]

# scor
player_score = 0
computer_score = 0

while True:
    print("1.", options[0])
    print("2.", options[1])
    print("3.", options[2])

    # validare input
    while True:
        choice = input("Choose 1, 2 or 3: ")

        if choice in ["1", "2", "3"]:
            player_choice = options[int(choice) - 1]
            break
        else:
            print("Invalid choice, try again!")

    print("You chose:", player_choice)

    computer_choice = random.choice(options)
    print("Computer chose:", computer_choice)

    # logica jocului + scor
    if player_choice == computer_choice:
        print("TIE!")
    elif (
        (player_choice == "Rock" and computer_choice == "Scissors") or
        (player_choice == "Scissors" and computer_choice == "Paper") or
        (player_choice == "Paper" and computer_choice == "Rock")
    ):
        print("👤 You win!")
        player_score += 1
    else:
        print("🖥 Computer wins!")
        computer_score += 1

    # afisare scor
    print("Score -> Player:", player_score, "| Computer:", computer_score)

    # replay
    again = input("Play again? (yes/no): ").lower()
    if again != "yes":
        print("Game over!")
        break
