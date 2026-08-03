import random

history = []
play = True       # Boolean

name = input("Enter your name: ").title()

while play:
    
    print("\n----- Guess the Number Game -----")
    print("1.PLAY")
    print("2.HISTORY")
    print("3.EXIT")
    
    choice = input("Enter your choice: ").lower()
    
    if choice == "1":
        
        number = random.randint(1, 10)
        attempts = 0
        
        while True:
            
            guess = int(input("Guess a number (1=10): "))
            attempts += 1
            
            if guess == number:
                print("Correct! You Won.")
                print(f"You guessed it in {attempts} attempts.")
                
                history.append(attempts)
                
                average = float(attempts)
                print(f"Attempts (floats): {average:.2f}")
                
                break
            
            elif guess < number:
                print("a little higher")
                
    elif choice == "2":
        
        if len(history) == 0:
            print("No History.")
            
        else:
            print("\nGame History")
            for i in range(len(history)):
                print(f"Game {i+1}: {history[i]} attempts")
                
    elif choice == "3":
        print("Thank you for playing,", name)
        play = False
        
    else:
        print("Invalid Choice")