import random
import sys

class Character:
    def __init__(self, name, hp, attack, defense):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.defense = defense
    
    def is_alive(self):
        return self.hp > 0
    
    def take_damage(self, dmg):
        dmg_taken = max(0, dmg - self.defense)
        self.hp -= dmg_taken
        return dmg_taken

class Player(Character):
    def __init__(self, name):
        super().__init__(name, 100, 15, 5)
        self.inventory = []

    def heal(self):
        if "potion" in self.inventory:
            self.hp += 30
            self.inventory.remove("potion")
            print("💊 You used a potion and healed 30 HP!")
        else:
            print("❌ No potion available!")

class Enemy(Character):
    def __init__(self, name, hp, attack, defense):
        super().__init__(name, hp, attack, defense)

def battle(player, enemy):
    print(f"\n⚔️ Battle Start: {player.name} vs {enemy.name} ⚔️")
    while player.is_alive() and enemy.is_alive():
        print(f"\n{player.name} HP: {player.hp} | {enemy.name} HP: {enemy.hp}")
        print("1. Attack")
        print("2. Heal")
        choice = input("Choose action: ")

        if choice == "1":
            dmg = enemy.take_damage(player.attack)
            print(f"You dealt {dmg} damage to {enemy.name}")
        elif choice == "2":
            player.heal()
        else:
            print("Invalid choice!")

        if enemy.is_alive():
            dmg = player.take_damage(enemy.attack)
            print(f"{enemy.name} attacks! You take {dmg} damage.")

    if player.is_alive():
        print(f"🎉 You defeated {enemy.name}!")
        loot = random.choice(["potion", "gold", None])
        if loot:
            player.inventory.append(loot)
            print(f"🎁 You found {loot}!")
    else:
        print("💀 You were defeated... Game Over.")
        sys.exit()

def explore(player):
    print("\n🌍 Exploring the world...")
    event = random.choice(["enemy", "treasure", "nothing"])
    
    if event == "enemy":
        enemy = Enemy("Goblin", 40, 10, 2)
        battle(player, enemy)
    elif event == "treasure":
        print("🎁 You found a potion!")
        player.inventory.append("potion")
    else:
        print("🌱 Nothing happened.")

def main():
    print("===== Command-Line RPG Game =====")
    name = input("Enter your hero's name: ")
    player = Player(name)

    while player.is_alive():
        print("\n--- Main Menu ---")
        print("1. Explore")
        print("2. View Inventory")
        print("3. Quit")
        choice = input("Choose action: ")

        if choice == "1":
            explore(player)
        elif choice == "2":
            print(f"💼 Inventory: {player.inventory}")
            print(f"HP: {player.hp}")
        elif choice == "3":
            print("👋 Exiting game. Thanks for playing!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
