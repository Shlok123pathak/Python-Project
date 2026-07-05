import random
while True:
 a = random.choice(["rock","paper","scissors"])
 b = input("rock paper scissors :   ").lower()
 while b not in ["rock", "paper", "scissors"]:
     b = input("paper, scissors, rock :  ").lower()

 print(f"computer chose: {a}")
 print(f"you chose: {b}")

 if a == b:
     print("Tie!")
 elif a == "rock" and b == "paper":
     print("You win!")
 elif a == "scissors" and b == "rock":
     print("You win!")
 elif a == "paper" and b == "scissors":
     print("You win!")
 else:
     print("You lose! ha ha ha")

 play_again = input("play again? (y/n)").lower()
 if play_again != "y":
     break

print("Thank you for playing")
