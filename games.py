import random

# 🎯 Choices available
choices = ["Stone", "Paper", "Scissors"]

# 📊 Score tracking
user_score = 0
computer_score = 0


# 🎮 Function to display menu
def show_menu():
    print("\n" + "="*35)
    print("   🎮 STONE PAPER SCISSORS 🎮")
    print("="*35)
    print("1. Play Game")
    print("2. Show Score")
    print("3. Exit")
    print("="*35)


# 🎲 Function to get computer choice
def get_computer_choice():
    return random.choice(choices)


# 🧠 Function to decide winner
def decide_winner(user, computer):
    global user_score, computer_score

    if user == computer:
        return "It's a Draw 🤝"

    elif (user == "Stone" and computer == "Scissors") or \
         (user == "Paper" and computer == "Stone") or \
         (user == "Scissors" and computer == "Paper"):
        user_score += 1
        return "You Win 🎉"

    else:
        computer_score += 1
        return "Computer Wins 🤖"


# 🕹️ Function to play one round
def play_game():
    print("\nChoose your move:")
    print("1. Stone")
    print("2. Paper")
    print("3. Scissors")

    try:
        user_input = int(input("Enter choice (1-3): "))
        user_choice = choices[user_input - 1]
    except:
        print("⚠️ Invalid input! Try again.")
        return

    computer_choice = get_computer_choice()

    print(f"\n🧍 You chose: {user_choice}")
    print(f"💻 Computer chose: {computer_choice}")

    result = decide_winner(user_choice, computer_choice)
    print(f"🏆 Result: {result}")


# 📈 Function to display score
def show_score():
    print("\n📊 SCORE BOARD")
    print("-"*25)
    print(f"You: {user_score}")
    print(f"Computer: {computer_score}")
    print("-"*25)


# 🔁 Main program loop
while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        play_game()
    elif choice == "2":
        show_score()
    elif choice == "3":
        print("\n👋 Thanks for playing! Goodbye!")
        break
    else:
        print("⚠️ Invalid choice! Please try again.")