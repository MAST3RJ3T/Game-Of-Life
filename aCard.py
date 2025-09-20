#importing functions
import random
from colorama import Fore
import time

#this file contains the function for the action cards. It creates all of the action cards, determines what the user will draw, and runs through it

#list for action cards which lose money and their value
lose = ['Get a pool','Start a family band','Buy a home cinema', 'Learn to skydive', 'Buy a designer suit', 'Start an online business', 'Buy a tropical aquarium', 'Buy a priceless painting', 'Purchase an adventure playground', 'Pass your driving test', 'Give moey to animal rescue', 'Sail around the world', 'Purchase your dream car', 'Climb Mount Everest', 'Create your dream setup']
loseAmount = [50000, 30000, 50000, 70000, 30000, 50000, 20000, 50000, 30000, 50000, 20000, 50000, 50000, 30000, 20000]

#list for action cards which gain money and their value
gain = ['Tax refund', 'Win the "Cleanest Setup" contest', 'Win the "Programmer of the Year" award', 'Win a typing competition', 'Your pet goldfish wins a ribbon', 'Build a quantum computer', 'Trace your familty tree', 'Set up a school', 'Write a novel', 'Create your first album']
gainAmount = [50000, 40000, 40000, 40000, 50000, 120000, 70000, 100000, 40000, 70000]

#list for action cards base on questions and their value
question = ['What does GPU stand for?', 'Who made the song "Crew Love"?', 'How do you say "to eat" in French?', 'What video game is Kratos from?', 'What hockey team did Tim Horton play for?', 'Who plays Batman in the Dark Knight movie trilogy?', 'What language has the most amount of words?', 'How many keys are on a "Tenkeyless" keyboard? <enter a number>', 'How many laws of motion did Newton create? <enter a number>', 'The song "Pray for Me" is used in what movie?','"Die For You" by the Weeknd is from what album?','What does "www" stand for in a website?', 'When was the first iPhone released? <enter a year>', 'What is Facebook\'s new name?', 'What is "01010101" in decimal form?', 'Is RAM or an SSD faster?', 'Are JavaScript and Java related? <y or n>', 'What is the hottest planet in the solar system?','What company invented the X86 architecture?', 'What Pixar movie is set in Paris?']
questionAnswer = ['graphics processing unit', 'drake', 'manger', 'god of war', 'toronto maple leafs', 'christian bale', 'english', '87', '3', 'black panther', 'starboy', 'world wide web', '2007', 'meta', '85', 'ram', 'n','venus', 'intel', 'ratatouille']
questionAmount = [60000, 50000, 60000, 50000, 60000, 70000, 50000, 70000, 70000, 50000, 50000, 70000, 50000, 60000, 60000, 50000, 50000, 70000, 60000, 50000,]

#list of numbers for miscellaneous action cards which let the user spin for money
misc = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]

#this function selects a random card from the lose cards list, displays it, then returns an integer to the player
def loseCards():
  card = random.choice(lose)
  num = lose.index(card)
  money = loseAmount[num]
  print(Fore.LIGHTRED_EX + '\nYour action card is: ' + card + '. You must pay the bank $' + str(money))
  del lose[num]
  del loseAmount[num]
  money = -1 * money
  return money 

#this function selects a random card from the gain cards list, displays it, then returns an integer to the player
def gainCards():
  card = random.choice(gain)
  num = gain.index(card)
  money = gainAmount[num]
  print(Fore.LIGHTGREEN_EX + '\nYour action card is: ' + card + '. You collect $' + str(money) + ' from the bank')
  del gain[num]
  del gainAmount[num]
  return money  

#this function selects a random card from the questions cards list, displays it, has the user answer, then returns an integer to the player
def questionCards():
  card = random.choice(question)
  num = question.index(card)
  answer = questionAnswer[num]
  money = questionAmount[num]
  print(Fore.LIGHTGREEN_EX + '\nYou got a trivia question. You have one chance to answer the question correctly.')
  print(Fore.LIGHTBLUE_EX + card)
  ans = input(Fore.WHITE + '\nEnter your answer: ' + Fore.LIGHTCYAN_EX)
  #deletes the question from the list so it's not selected again
  del question[num]
  del questionAnswer[num]
  del questionAmount[num]
  if ans.lower() == answer:
    print(Fore.LIGHTGREEN_EX + 'You got the question right. You collect $' + str(money) + ' from the bank')
    return money
  else:
    money = int(-1 * money/2)
    print(Fore.LIGHTRED_EX + 'You got the question wrong. The correct answer was: ' + answer + '. You must pay the bank $' + str(-1 * money))
    return money

#this function selects a random number from the misc list and determines what spin the player gets. It then returns an integer to the player
def miscCards():
  card = random.choice(misc)
  num = misc.index(card)
  del misc[num]  
  #this spin is for $10K x whatever number the user spins
  if card >= 1 and card <= 5:
    print(Fore.LIGHTGREEN_EX + '\nYour action card is a spin. You will recieve $10000 x whatever number you spin!')
    entr = input(Fore.WHITE + '\nPress Enter to spin -> ' + Fore.LIGHTCYAN_EX)
    time.sleep(1)
    spin = random.randint(1,10)
    money = spin * 10000
    print(Fore.LIGHTGREEN_EX + 'You spun a ' + str(spin) + ' and collect $' + str(money) + ' from the bank')
    return money 
    
    #this spin has an even number = $100K, and an odd number = $50K
  elif card >= 6 and card <= 10:
    print(Fore.LIGHTGREEN_EX + '\nYour action card is a spin. Even number = $100000. Odd number  = $50000')
    entr = input(Fore.WHITE + '\nPress Enter to spin -> ' + Fore.LIGHTCYAN_EX)
    time.sleep(1)
    spin = random.randint(1,10)
    if spin % 2 == 0:
      money = 100000
    else:
      money = 50000
    print(Fore.LIGHTGREEN_EX + 'You spun a ' + str(spin) + ' and collect $' + str(money) + ' from the bank')
    return money   
    #this spin has a range of numbers equal a certain amount. 
  elif card >= 11 and card <= 15:
    print(Fore.LIGHTGREEN_EX + '\nYour action card is a spin. 1-3 = $30000, 4-6 = $50000, 7-9 = $70000, 10 = $100000')
    entr = input(Fore.WHITE + '\nPress Enter to spin -> ' + Fore.LIGHTCYAN_EX)
    time.sleep(1)
    spin = random.randint(1,10)    
    if spin >= 1 and spin <= 3:
      money = 30000
    elif spin >= 4 and spin <= 6:
      money = 50000
    elif spin >= 7 and spin <= 9:
      money = 70000
    elif spin == 10:
      money = 100000
    print(Fore.LIGHTGREEN_EX + 'You spun a ' + str(spin) + ' and collect $' + str(money) + ' from the bank')   
    return money

#this function randomly selects what type of action card the player will get (lose,gain,question,misc), and returns the result of the function of that card
def actionCards():
  #if the list of questions is empty, it will be removed from being drawn
  types = ['lose','gain','question','misc']
  if lose == []:
    types.remove('lose')
    lose.apppend(False)
  elif gain == []:
    types.remove('gain')
    gain.append(False)
  elif question == []:
    types.remove('question')
    question.append(False)
  elif misc == []:
    types.remove('misc')
    misc.append(False)
    
  type = random.choice(types)
  #calling the function for the type of card drawn, returning an integer
  if type == 'lose':
    money = loseCards()
    return money

  elif type == 'gain':
    money = gainCards()
    return money

  elif type == 'question':
    money = questionCards()
    return money

  elif type == 'misc':
    money = miscCards()
    return money