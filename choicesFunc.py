#importing functions
import random
from colorama import Fore
import time
from spacesFunc import family

#this file contains functions to determine the player's path, such as occupation, night school, family, or the risky/safe path

#this function creates a list for each type of path. It takes in a players answer, and returns a path according to it. This is how players are able to traverse different paths from each other 
def path(choice):
  career= ['Blank','Action','Payday','Action','Action','Payday','Action','Action','Payday','Action','House']
  college = ['Blank','Action','Action','Action','Action','Action','STOP: Graduation','Action','Action','Action','Action','Action','Payday','Action','Action','Payday','Action','Action','Payday','Action','House']
  nightSchool = ['Action','House','Action','Action','Payday','Action','Action','Twins','Action','Baby']
  normal = ['Action','Action','Action','House','Action','Action','Payday','Action','Action','Action']
  family = ['Action','Baby','House','Baby','Twins','Action','Baby','Baby','House','STOP: Spin for babies']
  normal2 = ['Action','Action','Action','Payday','Action']
  safe = ['Action','Action','Action','Payday','Action','Action','House','Action','Action','Action','Action','Payday','Action','House','Action','Retirement']
  risky = ['Action','Gain $200K','Action','Lose $100K','Gain $300K','Lose $100K','Gain $200K','Payday','Action','Lose $300K','Action','Payday','Action','House','Action','Retirement']
  #if statements to determine what path is returned to the user
  if choice.lower() == 'career':
    return career
  elif choice.lower() == 'college':
    return college
  elif choice.lower() == 'y' or choice.lower() == 'n':
    return nightSchool
  elif choice.lower() == 'normal':
    return normal
  elif choice.lower() == 'family':
    return family
  elif choice.lower() == 'normal2':
    return normal2
  elif choice.lower() == 'safe':
    return safe
  elif choice.lower() == 'risky':
    return risky

#this function allows the player to select a job if they've selected the career path
def careerChoice(p,job, salary, career, careerSal):
  #selects and prints 2 random career jobs from the career list + it's corresponding salary to the player
  options = []
  sal = []
  for i in range(2):
    occupation = random.choice(career)
    num = career.index(occupation)
    pay = careerSal[num]
    options.append(occupation)
    sal.append(pay)
    del career[num]
    del careerSal[num]
  print(Fore.WHITE + '\nYou have 2 job options:')
  print(Fore.LIGHTGREEN_EX + options[0] + ' with a salary of $' + str(sal[0]))
  print(Fore.LIGHTGREEN_EX + options[1] + ' with a salary of $' + str(sal[1]))  
  #the player inputs whether they want job 1 or job 2
  while True:
    choice = input(Fore.WHITE + '\nEnter 1 for job one, 2 for job two: ' + Fore.LIGHTCYAN_EX)
    if choice == '1' or choice == '2':
      break
  #this adds the job and salary the player has selected to the job and salary list. The job/salary that wasn't selected is added back to the career and careerSal list 
  if choice == '1':
    job[p] = options[0]
    salary[p] = sal[0]
    career.append(options[1])
    careerSal.append(sal[1])
  elif choice == '2':
    job[p] = options[1]
    salary[p] = sal[1]
    career.append(options[0])
    careerSal.append(sal[0])
  print(Fore.WHITE + '\nYour job is: ' + Fore.LIGHTCYAN_EX + job[p] + Fore.WHITE + ' with a salary of $' + Fore.LIGHTCYAN_EX + str(salary[p]) )

#this function allows the user to select a job if they've chosen the college path
def collegeChoice(p,job,salary,college,collegeSal,playerPosition):
  #resets their position to 6 so they can spin again
  playerPosition[p] = 6
  print(Fore.WHITE + '\nSTOP! You landed on: ' + Fore.BLUE + 'GRADUATION')
  print(Fore.WHITE + 'Congratulations, you graduated!!!')
  options = []
  sal = []
  #selects and prints 2 random college jobs from the college list + it's corresponding salary to the player
  for i in range(2):
    occupation = random.choice(college)
    num = college.index(occupation)
    pay = collegeSal[num]
    options.append(occupation)
    sal.append(pay)
    del college[num]
    del collegeSal[num]
  print(Fore.WHITE + '\nYou have 2 job options:')
  print(Fore.LIGHTGREEN_EX + options[0] + ' with a salary of $' + str(sal[0]))
  print(Fore.LIGHTGREEN_EX + options[1] + ' with a salary of $' + str(sal[1]))  
  #the player inputs whether they want job 1 or job 2
  while True:
    choice = input(Fore.WHITE + '\nEnter 1 for job one, 2 for job two: ' + Fore.LIGHTCYAN_EX)
    if choice == '1' or choice == '2':
      break     
    #this adds the job and salary the player has selected to the job and salary list. The job/salary that wasn't selected is returned to the career/collegeSal list
  if choice == '1':
    job[p] = options[0]
    salary[p] = sal[0]
    college.append(options[1])
    collegeSal.append(sal[1])
  elif choice == '2':
    job[p] = options[1]
    salary[p] = sal[1]
    college.append(options[0])
    collegeSal.append(sal[0])
  print(Fore.WHITE + '\nYour job is: ' + Fore.LIGHTCYAN_EX + job[p] + Fore.WHITE + ' with a salary of $' + Fore.LIGHTCYAN_EX + str(salary[p]) )

#this function asks the player if they want to attend night school or not
def nightSchool(p,job,salary,college,collegeSal,playerPosition,pathCd,playerMoney,playerPath):
  print(Fore.WHITE + '\nTotal Money: $' + Fore.BLUE + str(playerMoney[p]))
  print(Fore.WHITE + 'STOP! Would you like to attend NIGHT SCHOOL? It costs $100K but allows to select a college job (2 options)?')
  #adding a letter to their pathcode and resetting their position so they can spin again
  if pathCd[p] == 'c':
    playerPosition[p] = 10
  elif pathCd[p] == 'C':
    playerPosition[p] = 20          
  while True:
    choice = input(Fore.WHITE + '\nEnter y or n: ' + Fore.LIGHTCYAN_EX)
    if choice.lower() == 'y' or choice.lower() == 'n':
      break
  #the path function is used to determine their path, which is then added to the playerPath list
  newPath = path(choice)
  playerPath[p] += newPath
  pathCd[p] += 'N'
  #if the player answers 'y', then the collegeChoice function will run to allow them to select a new job
  if choice.lower() == 'y':
    playerMoney[p] -= 100000
    print(Fore.WHITE + '\nTotal Money: $' + Fore.BLUE + str(playerMoney[p]))
    college.append(job[p])
    collegeSal.append(salary[p])
    collegeChoice(p,job,salary,college,collegeSal)

#this function asks the player if they want to take the family or normal path
def familyChoice(p,playerPosition,pathCd,playerMoney,playerPath):
  print(Fore.WHITE + '\nTotal Money: $' + Fore.BLUE + str(playerMoney[p]))
  print(Fore.WHITE + 'STOP! Would you like take the FAMILY path or NORMAL path. FAMILY gives you the chance to get kids or purchase houses')
  #adding a letter to their pathcode and resetting their position so they can spin again
  if pathCd[p] == 'cN':
    playerPosition[p] = 20
  elif pathCd[p] == 'CN':
    playerPosition[p] = 30   
  while True:
    choice = input(Fore.WHITE + '\nEnter family or normal: ' + Fore.LIGHTCYAN_EX)
    if choice.lower() == 'family' or choice.lower() == 'normal':
      break
  #the path function is used to determine their path, which is then added to the playerPath list
  newPath = path(choice)
  playerPath[p] += newPath
  #adding a letter to their pathcode based on their answer
  if choice.lower() == 'family':
    pathCd[p] += 'F'
  elif choice.lower() == 'normal':
    pathCd[p] += 'n'

#this function determines if the player will spin for kids or not
def spinForKids(p,pathCd,playerPath,totalK):
  #adding to their pathcode and using the path function to find out what path will be added
  newPath = path('normal2')
  playerPath[p] += newPath
  pathCd[p] += 'N2'
  #if the user has selected the family path, this code will run
  if 'F' in pathCd[p]:
    #runs the family function, returing the number of kids to the kids variable. It then adds it to the totak kids list
    kids = family()
    totalK[p] += kids
    print(Fore.WHITE + 'Total kids: ' + Fore.BLUE + str(totalK[p]) + Fore.WHITE + ' kid(s)')
    #user spins again
    entr = input(Fore.WHITE + '\nHit enter to spin again -> ')
    time.sleep(1)
    spin = random.randint(1,10)
    print('You spun a ' + Fore.LIGHTCYAN_EX + str(spin))

#this function asks the player if they want to take the risky or safe path
def riskyChoice(p,playerPosition,pathCd,playerMoney,playerPath):
  print(Fore.WHITE + '\nTotal Money: $' + Fore.BLUE + str(playerMoney[p]))
  print(Fore.WHITE + 'STOP! Would you like take the RISKY or SAFE path. RISKY gives you the chance to earn or lose $100K - $300K')
  ##adding a letter to their pathcode and resetting their position so they can spin again
  if 'c' in pathCd[p]:
    playerPosition[p] = 35
  elif 'C' in pathCd[p]:
    playerPosition[p] = 45   
  while True:
    choice = input(Fore.WHITE + '\nEnter risky or safe: ' + Fore.LIGHTCYAN_EX)
    if choice.lower() == 'risky' or choice.lower() == 'safe':
      break
  #using the path function to determine the player's path based on their answer. This is then added to the player path list
  newPath = path(choice)
  playerPath[p] += newPath
  #adding a letter to the players pathcode
  if choice.lower() == 'risky':
    pathCd[p] += 'R'
  elif choice.lower() == 'safe':
    pathCd[p] += 'S'  