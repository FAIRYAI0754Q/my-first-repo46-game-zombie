import time
import random

# 1. Initialize character stats
monster_health = 100
fairy_health = 80

# Define damage ranges
monster_attack_min = 10
monster_attack_max = 20
fairy_attack_min = 12
fairy_attack_max = 18

print("=== Monster vs Fairy Battle ===")
print(f"Monster Health: {monster_health} | Fairy Health: {fairy_health}\n")
time.sleep(1)

# 2. Main Game Loop
# The battle continues as long as both characters have health above 0
while monster_health > 0 and fairy_health > 0:
    
    # --- Monster's Turn ---
    # Generate a random damage value
    monster_damage = random.randint(monster_attack_min, monster_attack_max)
    fairy_health -= monster_damage 
    
    print(f"Monster attacks! Deals {monster_damage} damage.")
    
    # Check if Fairy has been defeated
    if fairy_health <= 0:
        fairy_health = 0 
        break 

    # --- Fairy's Turn ---
    # Generate a random damage value
    fairy_damage = random.randint(fairy_attack_min, fairy_attack_max)
    monster_health -= fairy_damage 

    print(f"Fairy attacks! Deals {fairy_damage} damage.")
    
    # Display current status after each round
    print(f"\n--- Current Stats ---")
    print(f"Monster Health: {monster_health} | Fairy Health: {fairy_health}\n")
    
    # Pause for 1.5 seconds to make the game readable
    time.sleep(1.5) 

# 3. Final Result
print("=== Game Over ===")
if monster_health > fairy_health:
    print("Monster Wins! ")
else:
    print("Fairy Wins! ")
