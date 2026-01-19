
import random

print('Hey, wake up')
print('heyyyyyy')
input('Press Enter to wake up from eternal dream')
print("Finally you've waken up")

print('')

print("""You have waken up from an eternal dream, everything is dark but a deem light
and a soft voice helps you to get out from the dark chamber you've been sleeping in.
Outside you see a green landscape full of trees and vegetation, you realize the voice
that woke you up is a fairy, she tells you that she'll be your guide in this adventure.""")

print("Hello hero, i'm Roa.")

print('')

class_ = int(input("""please tell me the class of hero you are:
1) Knight
2) Warlock
3) Barbarian
"""))

classes = ['Knight', 'Warlock', 'Barbarian']

hp = 0


if class_ == 1:
    print('A knight from diferent time, interesting')
    print()
    print('You have been equiped with a sword and shield, great for a balanced combat style.')
    hp = hp + 120
    
elif class_ == 2:
    print('A warlock with the knowledge of thausand years, magnigicent.')
    print()
    print('You have been equipped with a magic staff and a tome of spells, some pages are missing...')
    hp = hp + 100

else:
    print("You look like someone who doesn't like baths, you must be a barbarian, interesting.")                                                                                        
    print()
    print("You have been equiped with twin axes, great to tear up your enemies.")
    hp = hp + 140

print("Let the adventure begin")

road_1 = int(input("""In front of you are two roads:

1) A rocky road, you can see from where you stand a small river.
2) a simple path but a little dark becouse of the density of the trees.

¿Which path should we take?"""))

if road_1 == 1:
    print("""You take the first path and arrive to the river but suddenly a troll comes out of the trees.""")
    print()
    print('¡Get Ready to Battle!')
    from battle import battle
    hp = battle('Troll', 30, hp)
    print('HP status: ' + str(hp))
    print("""After the encounter you decide to take a rest and settle a camp on the side of the river, the night arrives and you can hear noises like if the forest was alive, your are falling sleep but you notice something or
          some one is aproching the camp but for some reason you can figth the sleepynes like if someone put a spell on you....""") 
else:
    print("You take the dark forest, as you keep walking you hear something in the distance.")
    print("As you get close you see a fire you see a small goblin cooking by the fire.")
    goblin_encounter = int(input("""What should we do:
1)Sneak attack
2)Aproach and try to interact with him
3)sneak past the goblin
"""))
    
    if goblin_encounter == 1:
        from d20 import roll
        from battle import battle
        dice = (roll())
        if dice > 10:
            print("Succesfull attack, you kill the goblin on the spot.")
        elif dice > 1:
            print("you miss the attack and the goblin spots you, get ready to battle")
            hp = battle('Goblin', 15, hp)
        else:
            print("You miss and fall into the pot where the goblin was cooking his meal and die....")
            print("GAME OVER")
            
    elif goblin_encounter == 2:
        goblin_answer = int(input("""GOBLIN: AAAGH!!!  You scared me human, maybe try a different aproach next time, so tell me
what brings you into these woods?
1) I recently woke up from a long dream and i´m looking for answers of who i am.
2) I really don't have a purpose, just a traveler looking for an adventure.
3) Looking for a companion to join me, are you interested?
"""))
        if goblin_answer == 1:
            print("""GOBLIN: Interesting, so you don´t remember anything at all, there might be someone who can help you
                  clearing up your mind and getting back your memories but let me tell you the path is a treacherous one
                  so be careful stranger.""")
        elif goblin_answer == 2:
            print("""GOBLIN: An adventure you say?????...... you do look like an adventurer, if you´re interested there's a cave
                not far from here, I've heard that theres a beast protecting a unique treasure inside of it but maybe it might be
                too much for you""")
        elif goblin_answer == 3 and class_ == 3:
            print("""GOBLIN: A companion you say..... i can smell it on you, the thirst for adventure, i think you and I are going to get along just fine""")
            print("""*GOBLIN* joined the party.""")
        else:
            print("""GOBLIN: No thanks I'm not interested in your kind, i like to play solo.""")
    else:
        print("""You pass by the goblin without him noticing you""")

print("""Your andaventure has just began, remember that every choice you make will affect your adventure so choose wisely adventurer.""")
print("""            TO BE CONTINUED...           """)
