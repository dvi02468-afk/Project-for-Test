secret=27
attempts=0
win=False
while attempts<5:
    guess=int(input("Enter your guess"))
    attempts=attempts+1
    if guess==secret:
        print("Correct! You win.")
        win=True
    elif guess>=22 and guess<27:
        print("Hot")
    elif guess>=15 and guess<22:
        print("Warm")
    elif guess>=10 and guess<15:
        print("Cold")
    else:
        print("Ice cold")
    remaining=5-attempts
    for i in range(remaining):
        print("heart")
if win==False:
    print("Game over! The correct number was 27")