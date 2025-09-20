#importing functions
import random
from colorama import Fore
import time

#this file contains all the functions for spaces the player can land on, like houses and family

#this function allows the player to purchase a house
def house(p,houses,buyPrice,salePrice,playerMoney):
  #prints 2 random houses from the houses list and displays it, the sale price, and selling price to the player
  options = []
  sal = []
  sell = []
  for i in range(2):
    choice = random.choice(houses)
    num = houses.index(choice)
    pay = buyPrice[num]
    sale = salePrice[num]
    options.append(choice)
    sal.append(pay)
    sell.append(sale)
    del houses[num]
    del buyPrice[num]
    del salePrice[num]
  print(Fore.WHITE + '\nYou have 2 house options:')
  print(options[0] + ' which costs $' + str(sal[0]) + ' which sells for $' + str(sell[0]))
  print(options[1] + ' which costs $' + str(sal[1]) + ' which sells for $' + str(sell[1]))  
  #lets the player can decide if they want to purchase house 1, 2, or none
  while True:
    choice = input('\nEnter 1 for house one, 2 for house two, 3 for none: ' + Fore.LIGHTCYAN_EX)
    if choice == '1' or choice == '2' or choice == '3':
      break     
  #depending on what the player selected, this adds the house's selling price to a list, and adds the unpurchased house, purchase/selling price back to their list
  if choice == '1':
    houses.append(options[1])
    buyPrice.append(sal[1])
    salePrice.append(sell[1])
    playerMoney[p] -= sal[0]
    print(Fore.WHITE + '\nYou selected: ' + Fore.LIGHTCYAN_EX + options[0])
    return sell[0]
  elif choice == '2':
    houses.append(options[0])
    buyPrice.append(sal[0])
    salePrice.append(sell[0])
    playerMoney[p] -= sal[1]
    print(Fore.WHITE + '\nYou selected: ' + Fore.LIGHTCYAN_EX + options[1])
    return sell[1]
  elif choice == '3':
    houses.append(options[0])
    buyPrice.append(sal[0])
    salePrice.append(sell[0])
    houses.append(options[1])
    buyPrice.append(sal[1])
    salePrice.append(sell[1])
    return 0

#this function allows the player to spin for kids if they selected the 'family' path
def family():
  #prints a message telling the user what they landed on, and input to let them spin. Sleep function adds delay to make it seem like a spinner
  print(Fore.WHITE + '\nSTOP! You landed on: ' + Fore.BLUE + 'SPIN FOR KIDS')
  print(Fore.WHITE + 'SPINNER VALUES -> KIDS:\n1-3 = 0 kids\n4-6 = 1 kid\n7-8 = 2 kids\n9-10 = 3 kids')
  entr = input(Fore.WHITE + '\nHit enter to spin the spinner -> ')
  time.sleep(1)
  num = random.randint(1,10)
  print(Fore.WHITE + 'You spun a ' + Fore.LIGHTCYAN_EX + str(num)) 
  #a message is printed and an integer is returned according to what the player spun
  if num >= 1 and num <= 3:
    print(Fore.WHITE + '0 kids are added to your family')
    return 0
  elif num >= 4 and num <= 6:
    print(Fore.WHITE + '1 kid is added to your family')
    return 1
  elif num >= 7 and num <= 8:
    print(Fore.WHITE + '2 kids are added to your family')
    return 2
  elif num >= 9 and num <= 10:
    print(Fore.WHITE + '3 kids are added to your family')
    return 3