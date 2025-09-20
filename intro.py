#importing functions
from colorama import Fore
import os
import time
import datetime

#this file contains functions for the start of the game before playing, such as msg, players, name, ready.

#this function writes the opening message to 'opening.txt' and diplays it to the user
def msg():
  #writing to a file
  r = open('opening.txt', 'w')
  r.write('---------------------------------------\n🎲 THE GAME OF LIFE (Python Edition) 🎲\n---------------------------------------\nWelcome to The Game Of Life, python edition. This is The Game of Life, but with slight modifications to adapt it to a text form. You\'ll be able to play from 2-4 players, and traverse the board. Getting a job, house, and more is all part of The Game of Life! The game is played until  The player who ends with the most money WINS!!!')
  r.close()

  #reading from the file
  r = open('opening.txt','r')
  print(Fore.GREEN + r.readline()[:-1])
  print(Fore.WHITE + r.readline()[:-1])
  print(Fore.GREEN + r.readline()[:-1])
  dateToday = datetime.datetime.now()
  year = dateToday.strftime('%Y')
  month = dateToday.strftime('%m')
  day = dateToday.strftime('%d')
  date ='              ' + day + '/' + month + '/' + year + '\n'
  print(date)
  print(Fore.WHITE + r.readline())
  r.close()

#this function asks the user how many people are playing
def players():
  while True:
    num = int(input(Fore.WHITE + '\nHow many players will be playing today? <2 to 4>: ' + Fore.LIGHTCYAN_EX))
    if num >= 2 and num <=4:
      return num

#this function asks each user to enter their name, writing/reading it from a file
def name(players):
  #writing to a file
  r = open('opening.txt','w')
  for i in range(players):
    name = input(Fore.WHITE + '\nEnter your name: ' + Fore.LIGHTCYAN_EX)
    r.write(name + '\n')
  r.close()

  #reading from that file
  r = open('opening.txt','r')
  for i in range(players):
    if i == 0:
      print(Fore.WHITE + '\nWELCOME ' + Fore.LIGHTCYAN_EX + r.readline())
    else:
      print(Fore.WHITE + 'WELCOME ' + Fore.LIGHTCYAN_EX + r.readline())
  r.close()
  rules()

#asks the user if they want to see the rules or not
def rules():
  while True:
    opt = input(Fore.WHITE + 'Do you need to see the rules? <y or n>: ' + Fore.LIGHTCYAN_EX)
    if opt.lower() == 'y' or opt.lower() == 'n':
      break
      
    #printing the rules if they user enters 'y'
  if opt.lower() == 'y':
    print(Fore.WHITE + '\nFor The Game of Life, you\'ll spin a spinner to move through the gameboard, making different choices. The objective is to end the game with the most amount of money.')
    print('\nThese are the spaces you can land on: ')
    print(Fore.GREEN + 'Action Card:' + Fore.WHITE +  'You can lose or gain money from action cards. Action cards can be a preset condition, question, or spin. Each card  = $100K at the end of the game')
    print(Fore.GREEN + 'House:' + Fore.WHITE + 'Allows you to purchase a house from 2 options')
    print(Fore.GREEN + 'Payday:' + Fore.WHITE + 'You earn your salary when landing on this space')
    print(Fore.GREEN + 'Baby/Twins:' + Fore.WHITE + 'Adds kid(s) to your family. Each kid earns you $50K at the end of the game')
    print(Fore.GREEN +'Gain/Lose:' + Fore.WHITE + 'If you select the Risky path, you can earn/lose money from these spaces')
    print(Fore.GREEN +'Retirement:' + Fore.WHITE +'You have finished the game and your total money is added up')
    print('\nThese are choices you can make:')
    print(Fore.GREEN +'Career:' + Fore.WHITE + 'Shorter overall gamepath (51 spaces) but lower salary ')
    print(Fore.GREEN + 'College:' + Fore.WHITE + 'Longer overall gamepath (61 spaces), costs $100K, but you get a higher salary')
    print(Fore.GREEN + 'Night School:' + Fore.WHITE + 'Costs $100K, allows you to get a college job')
    print(Fore.GREEN + 'Family:' + Fore.WHITE + 'Gives you the chance to get kids/purchase houses')
    print(Fore.GREEN + 'Normal:' + Fore.WHITE + 'Regular path with action cards, payday etc')
    print(Fore.GREEN + 'Risky:' + Fore.WHITE + 'Gives you the chance to earn or lose $100K to $300K')
    print(Fore.GREEN + 'Safe:' + Fore.WHITE + 'The same as normal, regular path with payday, action cards etc')
    
#asks the user if they are ready to play. Entering 'y' will continue the game
def ready():
  while True:
    answer = input(Fore.WHITE + '\nIs everyone ready to play <y or n>: ' + Fore.LIGHTCYAN_EX)
    if answer.lower() != 'y' and answer.lower() != 'n':
      continue
    elif answer.lower() == 'n':
      print(Fore.WHITE + 'The game is ending. Come back when everyone is ready!')
      break
    elif answer.lower() == 'y':
      print(Fore.BLUE + '\nLET\'S BEGIN!!!')
      #this will clear the console and have the program wait 2 seconds before running the actual game
      time.sleep(2)
      os.system('clear')
      break
  return answer
