import random

Snake=1
Water=2
Gun=3

Computer_score=0
User_score=0
choices=[Snake,Water,Gun]

Computer=int(random.choice(choices))

User=int(input('Enter your choice 1 for Snake 2 for Water and 3 for Gun : '))
if (User not in choices):
    print ('Invalid syntax please choose correct syntax')


elif (Computer==User):

    print (f'Game is a draw : \ncomputer choice : {Computer}')
    print (f'Computer score: {Computer_score} User score: {User_score}')


elif (Computer == 1 and User == 2) or (Computer == 2 and User == 3)  or (Computer==3 and User==1):
  
    print (f'your are loser : \ncomputer choice : {Computer}')
    Computer_score+=1
    print (f'your score: {User_score} computer score: {Computer_score}')
  
else:
    print (f'your Winner : \ncomputer choice : {Computer}')
    User_score+=1
    print (f'your  score: {User_score} computer score: {Computer_score}')
    
print('Thanks for using my game 🥰')