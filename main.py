#By: Tej Patel
#Completed: Saturday December 10 2022
#A version of the board game "The Game of Life", but in a text based format. Players spin a spinner and move around the board making choices, gaining/losing money. Whoever ends with the most amount of money is the winner. 

#importing functions
from colorama import Fore
import intro
import game

#calls the msg function. This displays the introduction to the user
intro.msg()

#while loop so the user can play again once they have finished
while True:
  
  #calls the players function and returns the number of players to 'players'.
  players = intro.players()

  #calls the name function, taking in the players variable. This has each player enter their name
  intro.name(players)

  #calls the ready function and returns the answer to 'answer'. Asks the user if they are ready to play. If the user enters 'n', the while loop will break and the game will end
  answer = intro.ready()
  if answer == 'n':
    print(Fore.RED + '\nGAME OVER')
    break

  #calls the play function, taking in players, and returns the final totals/names to 'total' and 'names'. This runs the actual game
  total,names = game.play(players)
  
  #calls the winner function, taking in total and names. This displays the winner/standings to the user
  game.winner(total,names)

  #asks the user if they want to play again. if 'y', the while loop continues. If 'n', the loop breaks and the program ends
  while True:
    answer = input('Would you like to play again <y or n>? ')
    if answer.lower() == 'y' or answer.lower() == 'n':
      break
  if answer.lower() == 'n':    
    break