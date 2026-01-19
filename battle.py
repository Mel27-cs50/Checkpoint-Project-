import random



def battle(a, b, c):
    
    monster_class = a
    monster_hp = b
    hp = c

    print(a + ', HP: ' + str(b))

    while monster_hp > 0 and hp > 0:
        input('Press enter to attack')
        attack = random.randint(0, 10)
        monster_attack = random.randint(1, 30)
        
        if attack == 10:
            print("""SLASH!!!!
                    You have hit a perfect strike.""")
            monster_hp = 0
            
        elif attack == 0:
            print("""You've missed....pooorly.""")
            print("""The monster swings at you and hits you""")
            hp = max(0, hp - monster_attack)

          
        else:
            print("You hit the monster but he still stands, try hitting him harder next time")
            print("""The monster swings at you and hits you""")
            monster_hp = max(0, monster_hp - attack)
            hp = max(0, hp - monster_attack)

            

    if monster_hp == 0:
        print("Great, you've slayed the " + a + " that was a close one.")
        
    elif hp == 0:
        print("¡GAME OVER!")
    return hp

"battle('Troll', 30, 50)"

