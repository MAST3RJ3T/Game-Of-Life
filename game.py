#importing functions
from colorama import Fore
import random
import os
import time
import datetime
import aCard
import choicesFunc
import spacesFunc

#this file runs the main game and determines who's the winner

#all of these functions create lists based on how many people are playing
#creates a list which contains each player's total money (integers)
def createPlayerMoney(players):
  money = [] 
  for i in range(players):
    money.append(200000)
  return money

#creates a list that contains each player's total numerical position (integers)
def createPosition(players):
  position = []
  for i in range(players):
    position.append(0)
  return position

#creates a list that contains the number of action cards each player has (integers)
def totalActionCards(players):
  cards = []
  for i in range(players):
    cards.append(0)
  return cards

#creates a list that contains the total number of kids each player has (integers)
def totalKids(players):
  kids = []
  for i in range(players):
    kids.append(0)
  return kids

#creates a list that contains the total selling price of a player's houses (integers)
def totalHouses(players):
  houses = []
  for i in range(players):
    houses.append(0)
  return houses

#creates a list that contains what job each player has (booleans that become strings)
def jobs(players):
  job = []
  for i in range(players):
    job.append(False)
  return job

#creates a list that contains each players salary according to their job (booleans that become strings)
def salaries(players):
  salary = []
  for i in range(players):
    salary.append(False)
  return salary

#creates a list that contains each players path. Each time the path function is used, the returned path is added to this list, holding the player's overall gamepath (empty then strings) 
def playerPaths(players):
  path = []
  for i in range(players):
    path.append([])
  return path

#creates a list that contains how many loans each player has taken out (integers)
def loan(players):
  loans = []
  for i in range(players):
    loans.append(0)
  return loans

#creates a list that contains each players pathcode. This allows the program to determine how far the player has moved along their gamepath, allowing them to make different choices (strings)
def pathCode(players):
  path = []
  for i in range(players):
    path.append('')
  return path  

#creates a list that contains the number of players as it's own element(integers)
def totalPlayers(players):
  totPlayers = []
  num = 0
  for i in range(players):
    num += 1
    totPlayers.append(num)
  return totPlayers

#this function is the main game. this will keep on running until each player has reached the end
def play(players):
  #calling all of the above functions and assigning them to variables
  playerMoney = createPlayerMoney(players)
  playerPosition = createPosition(players)
  totalAC = totalActionCards(players)
  totalK = totalKids(players)
  totalH = totalHouses(players)
  job = jobs(players)
  salary = salaries(players)
  playerPath = playerPaths(players)
  loans = loan(players)
  pathCd = pathCode(players)
  totalP = totalPlayers(players)
  #blank lists which hold final totals and names 
  finalT = []
  finalName = []

  #creating lists for houses/prices, career jobs/salaries, college jobs/salaries
  houses = ['Teepee','Studio Apartment', 'Beach Hut', 'Cozy Cottage', 'Houseboat','Eco House', 'Luxury Apartment', 'Family House', 'Dream Villa','Farmhouse', 'Windmill', 'City Penthouse', 'Ranch', 'Island Holiday Home']
  buyPrice = [100000,100000,100000,150000,200000,200000,250000,250000,300000,300000,350000,600000,600000,600000]
  salePrice = [150000,150000,150000,200000,300000,300000,300000,300000,380000,380000,500000,700000,750000,800000]

  career = ['Police Officer', 'Farmer', 'Actor', 'Athlete', 'Stun Performer', 'Mechanic', 'Musician']
  careerSal = [50000,80000,50000,100000,50000,50000,50000]

  college = ['Teacher', 'Computer Engineer', 'Vet', 'Brain Surgeon', 'Pilot', 'Rocket Scientist', 'Lawyer']
  collegeSal = [80000,100000,100000,130000,100000,100000,120000]
  
#list which holds the bonus each player gets for finishing in a certain place + a string of that position
  retirementMoney = [100000,200000,300000,400000]
  retirementPosition = ['4th','3rd','2nd','1st']

  #reads all of the names in the 'opening.txt' file into a list
  r = open('opening.txt','r')
  names = r.readlines()
  r.close()

  #while loop to keep the game going until everyone has reached the end
  while True:
    #for loop which allows one player to go at a time
    for p in range(players):
      print(Fore.GREEN + '---------------------------------------')
      print(Fore.WHITE + '🎲 THE GAME OF LIFE (Python Edition) 🎲')
      print(Fore.GREEN + '---------------------------------------')
      dateToday = datetime.datetime.now()
      year = dateToday.strftime('%Y')
      month = dateToday.strftime('%m')
      day = dateToday.strftime('%d')
      date = '              ' + day + '/' + month + '/' + year
      print(date)
      print(Fore.WHITE + '\nIt is ' + Fore.BLUE + names[p][0:-1] + '\'s' + Fore.WHITE +  ' turn')

      #conditional statement when the player first starts. This makes them choose whether they're taking the college/career path
      if playerPath[p] == []:
        print(Fore.WHITE + '\nWould you like to select the college or carrer path. Career has a shorter path (51 spaces). College takes longer (61 spaces), costs $100K, but provides you with a higher salary.')
        while True:
          choice = input(Fore.WHITE + '\nEnter college or career: ' + Fore.LIGHTCYAN_EX)
          if choice.lower() == 'college' or choice.lower() == 'career':
            break
        #path function is used to determine the path based on the players answer
        newPath = choicesFunc.path(choice)
        playerPath[p] += newPath
        if choice.lower() == 'career':
          choicesFunc.careerChoice(p,job,salary,career,careerSal)
          pathCd[p] += 'c'
        if choice.lower() == 'college':
          playerMoney[p] -= 100000
          print(Fore.WHITE + 'Total Money: $' + Fore.BLUE + str(playerMoney[p]))
          pathCd[p] += 'C'

      #the initial spin of the player which determines how many spaces they've moved forward. It adds this number to their position
      entr = input(Fore.WHITE + '\nHit enter to spin the spinner -> ')
      time.sleep(1)
      spin = random.randint(1,10)
      print('You spun a ' + Fore.LIGHTCYAN_EX + str(spin))
      playerPosition[p] += spin

      #Graduation. Conditional statement when the player's position is greater/equal to 6. If they've selected the college path, this runs
      if playerPosition[p] >= 6 and job[p] == False:
        #collegeChoice function is called
        choicesFunc.collegeChoice(p,job,salary,college,collegeSal,playerPosition)
        #user spins again
        entr = input(Fore.WHITE + '\nHit enter to spin again -> ')
        time.sleep(1)
        spin = random.randint(1,10)
        print('You spun a ' + Fore.LIGHTCYAN_EX + str(spin))
        playerPosition[p] += spin

      #NightSchool. Runs when the player's position is greater than 10 or 20 and they have 'c' or 'C' in their pathcode. Asks them if they want to take nightschool or not, running the nightSchool function
      if (playerPosition[p] > 10 and pathCd[p] == 'c') or (playerPosition[p] > 20 and pathCd[p] == 'C'):
        choicesFunc.nightSchool(p,job,salary,college,collegeSal,playerPosition,pathCd,playerMoney,playerPath)
        entr = input(Fore.WHITE + '\nHit enter to spin again -> ')
        time.sleep(1)
        spin = random.randint(1,10)
        print('You spun a ' + Fore.LIGHTCYAN_EX + str(spin))
        playerPosition[p] += spin

      #Family or normal path. Runs when the player's position is greater than 20 or 30, and they have 'cN or 'CN'. Asks the player if they want to take the family or normal path
      if (playerPosition[p] > 20 and pathCd[p] == 'cN') or (playerPosition[p] > 30 and pathCd[p] == 'CN'):
        #familyChoice function is called
        choicesFunc.familyChoice(p,playerPosition,pathCd,playerMoney,playerPath)
        entr = input(Fore.WHITE + '\nHit enter to spin again -> ')
        time.sleep(1)
        spin = random.randint(1,10)
        print('You spun a ' + Fore.LIGHTCYAN_EX + str(spin))
        playerPosition[p] += spin

      #Spin for kids. If the player's position is greater/equal to 30 or 40, the length of their pathcode is 3, and they have 'c' or 'C' in it, this runs. Lets the user spin for kids
      if ((playerPosition[p] >= 30) and (len(pathCd[p]) == 3) and ('c' in pathCd[p])) or ((playerPosition[p] >= 40) and (len(pathCd[p]) == 3) and ('C' in pathCd[p])):
        #runs the spinForKids function
        choicesFunc.spinForKids(p,pathCd,playerPath,totalK)

      #Risky or safe path. If the player's position is greater than 35 or 45, the length of their pathcode is 5, and they have 'c' or 'C' in it, this runs. Asks the player if they want to select the safe/risky path
      if ((playerPosition[p] > 35) and (len(pathCd[p]) == 5) and ('c' in pathCd[p])) or ((playerPosition[p] > 45) and (len(pathCd[p])) == 5 and ('C' in pathCd[p])):
        #riskyChoice function is called
        choicesFunc.riskyChoice(p,playerPosition,pathCd,playerMoney,playerPath)
        entr = input(Fore.WHITE + '\nHit enter to spin again -> ')
        time.sleep(1)
        spin = random.randint(1,10)
        print('You spun a ' + Fore.LIGHTCYAN_EX + str(spin))
        playerPosition[p] += spin

      #Retirement. If the player's position is greater than 50 or 60, and 'c' or 'C' is in their pathcode, this runs. Sets the player's position to 51 or 61 to indicate the player has finished
      if (playerPosition[p] > 50 and 'c' in pathCd[p]) or (playerPosition[p] > 60 and 'C' in pathCd[p]):
        if 'c' in pathCd[p]:
          playerPosition[p] = 51
        elif 'C' in pathCd[p]:
          playerPosition[p] = 61

      #takes the player's position and finds what space the player has landed on. It assigns this string to position 
      position = playerPath[p][playerPosition[p]]     

      #if the player lands on an action card, this runs.
      if position == 'Action':
        print(Fore.WHITE + '\nTotal Money: $' + Fore.BLUE + str(playerMoney[p]))
        print(Fore.WHITE + 'You landed on: ' + Fore.BLUE + 'ACTION CARD')
        #calls the actionCards function, adding up the returned money to the players total + adding 1 to total action cards
        money = aCard.actionCards()
        playerMoney[p] += money
        totalAC[p] += 1
        print(Fore.WHITE + 'Total Action Cards: ' + Fore.BLUE + str(totalAC[p]))

      #if the player lands on baby or twins, this runs
      elif position == 'Baby' or position == 'Twins':
        print(Fore.WHITE + '\nYou landed on: ' + Fore.BLUE + position)
        #if they land on baby, 1 is added to their total kids
        if position == 'Baby':
          k = '1 kid is'
          totalK[p] += 1
          #if they land on twins, 2 is added to their total kids
        elif position == 'Twins':
          k = '2 kids are'
          totalK[p] += 2          
        print(Fore.WHITE + k + ' added to your family. \nTotal kids: ' + Fore.BLUE + str(totalK[p]) + Fore.WHITE + ' kid(s)')

      #if the player lands on house, this runs. 
      elif position == 'House':
        print(Fore.WHITE + '\nTotal Money: $' + Fore.BLUE + str(playerMoney[p]))
        print(Fore.WHITE + 'You landed on: ' + Fore.BLUE + 'HOUSE')
        #the house function is called. The selling price of the house selected is added to total house
        money = spacesFunc.house(p,houses,buyPrice,salePrice,playerMoney)
        totalH[p] += money

      #if the player lands on payday, this runs. Adds their salary to their total money
      elif position == 'Payday':
        print(Fore.WHITE + '\nTotal Money: $' + Fore.BLUE + str(playerMoney[p]))
        print(Fore.WHITE + 'You landed on: ' + Fore.BLUE + 'PAYDAY')
        print(Fore.WHITE + 'You earn $' + Fore.BLUE + str(salary[p]))
        playerMoney[p] += salary[p]

      #if the player lands on a gain or lose spot, this runs. 
      elif position == 'Gain $200K' or position == 'Gain $300K' or position == 'Lose $100K' or position == 'Lose $300K':
        print(Fore.WHITE + '\nTotal Money: $' + Fore.BLUE + str(playerMoney[p]))
        print(Fore.WHITE + 'You landed on: ' + Fore.BLUE + position)
        #makes the first digit and int and multiplies it by 100000 to get the actual money lost or gained
        m = int(position[6])
        m = m * 100000
        if 'Gain' in position:
          playerMoney[p] += m
        elif 'Lose' in position:
          playerMoney[p] -= m

      #if the player has finished and has retired, this runs.
      elif position == 'Retirement':
        print(Fore.GREEN + '\nCONGRATULATIONS! YOU HAVE RETIRED!')
        #determines their bonus and prints what position they finished in
        place = retirementPosition.pop()
        bonus = retirementMoney.pop()
        print('You finished ' + place + ', so you earn a bonus of $' + str(bonus))
        #adds up all of their money, action cards, kids, and houses to determine their final total. Subtracts 600000 for every loan
        total = 0
        total += bonus
        total += playerMoney[p]
        total += totalAC[p] * 100000
        total += totalK[p] * 50000
        total += totalH[p]
        for i in range(loans[p]):
          total -= 60000
        #appends this total to a list, as well as that player's name
        finalT.append(total)
        finalName.append(names[p][0:-1])
        #if only 1 player remains, finalT and finalName are returned, ending this game
        if players == 1:
          time.sleep(4)
          return finalT, finalName

      #if the player hasn't retired yet, this runs. 
      if position != 'Retirement':
        #determines if the player needs to take out any loans
        if playerMoney[p] < 0:
          print(Fore.WHITE + '\nYou have gone into debt and need to take out a loan. Every loan is $50K and costs $60K to pay back')
          while playerMoney[p] < 0:
            playerMoney[p] += 50000
            loans[p] += 1
        #prints the player's total money, loans, and spaces until retirement
        print(Fore.WHITE + '\nTotal Money: $' + Fore.BLUE + str(playerMoney[p]))
        print(Fore.WHITE + 'Total Loans: ' + Fore.BLUE + str(loans[p]))
        if 'c' in pathCd[p]:
          retire = 51 - playerPosition[p]
          print(Fore.WHITE + 'Spaces Until Retirement: ' + Fore.BLUE + str(retire))
        elif 'C' in pathCd[p]:
          retire = 61 - playerPosition[p]
          print(Fore.WHITE + 'Spaces Until Retirement: ' + Fore.BLUE + str(retire))      

      #once every player has gone (end of the iteration), this runs to determine if anyone has retired yet
      if (totalP[p] == totalP[-1]) and (players >= 2 and players <= 4) and (finalT != []):
        playerDone = []
        #finds which players have retired
        for i in totalP:
          if playerPosition[totalP.index(i)] == 51 and 'c' in pathCd[totalP.index(i)]:
            playerDone.append(i)
          elif playerPosition[totalP.index(i)] == 61 and 'C' in pathCd[totalP.index(i)]:
            playerDone.append(i)
        #the players which have retired have all their values deleted from these lists, so they stop playing
        for d in playerDone:
          del playerMoney[totalP.index(d)]
          del playerPosition[totalP.index(d)]
          del totalAC[totalP.index(d)]
          del totalK[totalP.index(d)]
          del totalH[totalP.index(d)]
          del job[totalP.index(d)]
          del salary[totalP.index(d)]
          del playerPath[totalP.index(d)]
          del loans[totalP.index(d)]
          del pathCd[totalP.index(d)]
          del names[totalP.index(d)]
          players -= 1
          totalP.remove(d)
          #if no more players remain (everyone has finished) finalT and finalName are returned 
        if players == 0:
          return finalT, finalName
          
      #once a player has finished their turn, there is a 4 second delay before clearing the console and moving onto the next player  
      time.sleep(4)    
      os.system('clear')

#this function prints out who the winner is, and everyone's total
def winner(total,names):
  os.system('clear')
  print(Fore.LIGHTYELLOW_EX + 'AND THE WINNER IS...\n')
  time.sleep(4)
  place = 0
  while True:
    place += 1
    if len(total) >= 2 and len(total) <= 4:
      money = max(total)
      ind = total.index(money)
      person = names[ind]
      #prints out the winner in light green
      if place == 1:
        print(Fore.LIGHTGREEN_EX + str(place) + ': WINNER - ' + person + ' with $' + str(money))
      else:
        print(Fore.WHITE + str(place) + ': ' + person + ' with $' + str(money))
      del total[ind]
      del names[ind]
    else:
      money = 0
      for i in total:
        money += i
      person = ''
      for i in names:
        person += i
      print(Fore.WHITE + str(place) + ': ' + person + ' with $' + str(money))
      break

  print(Fore.WHITE + '\n\n🎉THANKS FOR PLAYING🎉')
  print('I hope you enjoyed it :)')