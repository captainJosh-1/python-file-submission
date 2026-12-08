print("[CHETAN RAJPUT, V sem]")
print("Enrollment No.- 0863CS241056")

print('''
--------------------------------------
        Lets Play Game
        Rock Paper Scissor
--------------------------------------
            Rules
    Rock -- Paper = Paper
  Paper -- Scissor = Scissor
    Rock -- Scissor =Rock
--------------------------------------
''')

u1 = input('Enter player 1 name :')
u2 = input('Enter player 2 name :')

c1 = input('Player 1 choose r/p/s :')
c2 = input('Player 2 choose r/p/s :')

if c1 == c2:
    print('Its DRAW !!')

elif ((c1 == 'r' and c2 == 's') or
      (c1 == 's' and c2 == 'p') or
      (c1 == 'p' and c2 == 'r')):
    print(u1, 'WON')

elif ((c2 == 'r' and c1 == 's') or
      (c2 == 's' and c1 == 'p') or
      (c2 == 'p' and c1 == 'r')):
    print(u2, 'WON')

else:
    print('Invalid choice')