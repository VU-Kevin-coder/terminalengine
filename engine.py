import random

def calculate_damage(current_hp, damage):
    current_hp = current_hp - damage
    if current_hp < 0:
        current_hp = 0
    return current_hp

def is_game_over(hp, score):
    if hp <= 0:
        return True
    elif score >= 100:
        return True
    else:
        return False

hp = 100
score = 0
quit_game = False

print("--- Welcome to Terminal Hero Engine! ---")

while quit_game == False and is_game_over(hp, score) == False:
    print()
    print("--------------------------------")
    print("HP: " + str(hp) + " | Score: " + str(score))
    print("--------------------------------")
    
    action = input("Choose action - (1) Explore, (2) Rest, (3) Quit: ")
    
    if action == "1" or action == "explore":
        event = random.randint(0, 1)
        
        if event == 0:
            damage_taken = random.randint(10, 25)
            hp = calculate_damage(hp, damage_taken)
            print("You hit a trap! You lost " + str(damage_taken) + " HP.")
        else:
            score = score + 20
            print("You found treasure! You gained 20 Score.")

    elif action == "2" or action == "rest":
        score = score - 5
        hp = hp + 15
        print("You rested! +15 HP, -5 Score.")

    elif action == "3" or action == "quit":
        quit_game = True

    else:
        print("Invalid choice, try again.")

    # Check game state at the end of the frame
    if is_game_over(hp, score):
        break

print()
print("==================================")

if quit_game == True:
    print("Game Over: You quit early.")
elif score >= 100:
    print("VICTORY! You reached 100 score!")
elif hp <= 0:
    print("GAME OVER! You ran out of HP.")

print("Final HP: " + str(hp))
print("Final Score: " + str(score))
print("==================================")

