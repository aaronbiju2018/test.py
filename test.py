x=65
attempt=5

while attempt>0:
    guess=int(input("Guess the number: "))
    if guess==x:
        print("You guesses the number correctly")
    else:
        print("You did not guess the number correctly")
    attempt=attempt-1
    if attempt==0:
         print("Game over")