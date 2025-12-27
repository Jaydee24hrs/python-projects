# -*- coding: UTF-8 -*-

# NIIT PROJECT
# Author  : JAYDEE SUPEB
# Github  : https://github.com/BECJ356
# Contact : https://m.me/JAYDEE
# Language: Python(3.11.2)
# Date    : 24-01-2023
import time as tm
import re
import random
import os, base64, sys, time
from pprint import pformat
# decoil code of function for help with email verification....
def createm1():
        os.system("clear")
        sprint(logo, 0.3)
        pattern= "[a-zA-Z0-9]+@[a-zA-Z]+\.(com| edu | net)"
        for User_input in range(3):
            User_input=input('Create an Email:')
            if(re.search(pattern, User_input)):
                 print('Email created Successfully')
                 return(verirfied1())
                 break
            elif User_input!=pattern:
                  print('Email Must contain an Upper&Lower Case,Number..')
        else:
            print('Time out...\nTry AGAIN later')

def verified12():
      os.system("clear")
      sprint(logo, 0.5)
      pattern= "[a-zA-Z0-9]+@[a-zA-Z]+\.(com| edu | net)"
      for User_input in range(3):
          User_input=input('Log-in Email:')
          if(re.search(pattern, User_input)):
               return('valid email')
               break
          elif User_input!=pattern:
               print('Invalid Email')
      else:
          print('Dont have an Email?\nCreate an Email-->' )
          print(createm1())

'''Now the real back end login page code for EMAIL.verification'''
def createm12():
        os.system("clear")
        sprint(logo, 0.6)
        pattern= "[a-zA-Z0-9]+@[a-zA-Z]+\.(com| edu | net)"
        for User_input in range(3):
            User_input=input('Create an Email:')
            if(re.search(pattern, User_input)):
                 print('Email created Successfully')
                 return(verified12())
                 break
            elif User_input!=pattern:
                  print('Email Must contain an Upper&Lower Case,Number')
        else:
            return('Time out...\nTry AGAIN later')



'''THE BEGINNING CODE !!!!!!!!!!!
OF THE PROJECT!!!!!!'''
# Basic colors
black="\033[0;30m"
red="\033[0;31m"
green="\033[0;32m"
yellow="\033[0;33m"  
blue="\033[0;34m"
purple="\033[0;35m"
cyan="\033[0;36m"
white="\033[0;37m"


# Snippets
ask = green + '\n[' + white + '?' + green + '] '+ yellow
success = green + '\n[' + white + '√' + green + '] '
error = red + '\n[' + white + '!' + red + '] '
info= yellow + '\n[' + white + '+' + yellow + '] '+ cyan

pwd=os.getcwd()

logo =f'''
{green}    █████████████     ████████ ████████ ████████ ████████████████████████         ██     ██  ███   ███████
{green}   █             █    █       █        █        █                        █        ██     ██ █      ██   ███
{yellow}  █    █████████  █   █ █████ █ ██████ █ ██████ █ █████████████████████ █         ██  █  ███    █  ██    ███
{yellow}   █   ██████████  █  █ █████                     █████████████████████  █        ██     ██ █      ██   ███
{red}  █    ███████████  █ █ █████   ██████   ██████          ███████        █         ██     ██  ███   ███████
{red}   █   █████  █████  █  █████   ██████   ██████     █    ███████         █
{red}  █    █████   █████  █ █████ █ ██████ █ ██████    █ █   ███████  ██████ ██ █████           ████████       ██████████████         ████████        █████████             
{blue}   █   █████ █  █████   █████   ██████   ██████   █ █ █  ███████ ██ █ █ █ █ █████          █████ ████     ████████    █████     ███      ███     ██     ████
{blue}  █    █████  █  █████  █████ █ ██████ █ ██████   ███ █  ███████ █ █ █ █ ██ █████         ██████ █████   ██████               ████        ████  ████      ███
{cyan}   █   █████ █ █  █████ █████   ██████   ██████  ██ █ ██ ███████ ██ █ █ ██  █████         ████    ████   ██████              ███            ███  ███       
{cyan}  █    █████ █  █  ██████████   ██████   ██████  █ ███ █ ███████ █ █ █ █ █  █████       ██████  █  ████  ██████      ██████  ███            ███   ██████████
{white}   █   █████ █   █  █████████ █ ██████ █ ██████ █ █ █  █ ███████ ██ █ █ █ █ █████       █████  █   █████  ██████       █████  ████        ████            ███
{blue}  █          █    █           █        █        ████████          ██ █ █ ██ █████      ██████ █ █ █ ████   ████████    █████   ████      ████   ████      ███
{yellow}   ██████████     ████████████ ████████ ████████        ██████████  ███████ █████████████████ █  █  █████   ███████████████       █████████      ███████████

{purple}                                                                                            [By JAYDEE SUPEB]
'''

# Normal slowly printer
def sprint(sentence, second=0.04):
    for word in sentence:
        sys.stdout.write(word)
        sys.stdout.flush()
        time.sleep(second)

def sprinti():
    return sprint('LOADING...\n', second=0.2)

#introduction page in functions
def main():
    tm.sleep(1.0)
    page1=(f"\n         ~~~~~~||||~~~~ WELCOME To NIIT an INSTITUTION  Of Total SUCCESS ~~~~~||||~~~~~~~ \nkindly SIGN-UP an ACCOUNT Now \nFill in the Following INFORMATION to Continue \n")
    sprint(page1, 0.01)
    name=input('██████ ~~ Pls Enter your name:')
    greatttt=('Hello, ')+ name.lstrip().rstrip().capitalize()
    sprint(greatttt, 0.1)
    Gender=input('\nGender-MALE OR FEMALE:')
    uuu=(Gender.lstrip().rstrip().capitalize())
    print(uuu)




# About section of script
def about():
    sprint(logo, 0.001)
    oppo = (f"{cyan}[ToolName]  {purple} :[NIIT BACK PORTER]\n{cyan}[Version]   {purple} :[3.11]\n{cyan}[Author]    {purple} :[JAYDEE SUPEB]\n{cyan}[Github]    {purple} :[https://github.com/Becj356]\n{cyan}[Messenger] {purple} :[https://m.me/Becj356]\n{cyan}[Email]     {purple} :[becj356@gmail.com]\n")
    sprint(oppo, 0.01)
    ret=input(ask+"Press 1 To Sign-Up , 0 To Login is Already a User > "+green)
    if ret=="1":
        main()
    else: 
        exit()

print(about())

Place=input('Loation:')
print(Place)
tm.sleep(0.6)
sprinti()


for number in range(3):
    Age=int(input('Enter your Age:'))
    if Age>=20:
        print('ADULT')
        break
    elif Age>=13 or Age==19:
        print('Teenager')
        break
    elif Age<13 or Age<=6:
         if Age<6 or Age>=0:
              print('ATTEMPT",number+1')
              print('Under Age\nInput a Valid Age')
else:
    print('Attempted 3 Times,Try again later')
   
   
print('Hello ' + name.capitalize() + ', Congratulations,You are up too our Age On TERMS&CONDITION')


Thoughts=input('what Course are you studying?:')
Mind=input('Would you like to Comment about it?:')

Lecture_hour =int(input('Enter Lectures hour e.g 5=5pm:'))
print((Lecture_hour),(':00'))


#the email section
def verified1():
      pattern= "[a-zA-Z0-9]+@[a-zA-Z]+\.(com| edu | net)"
      for User_input in range(3):
          User_input=input('Log-in Email:')
          if(re.search(pattern, User_input)):
               return('valid Email')
               break
          elif User_input!=pattern:
               print('Invalid Email')
      else:
          print('Dont have an Email?\nCreate an Email Now-->' )
          print(createm12())
print(verified1())

             #username
Username=input('Enter a Username:')
print('Hello ' + Username )

#Password Verification
for password in range(3):
    pattern= "[a-zA-Z0-9]"
    password=input('Enter password:')
    if(re.findall(pattern, password)):
         print('Logged in Succesfull')
         break
    elif password!=pattern:
         print('Incorrect password')
else:
    print('Try Again Later...!!!!')


password=input('please Enter password:')
print(password)
verification=input('please verify you are not a Bot;State YES if you are and NO if not:')
print(verification)
tm.sleep(0.5)

comfirmation=input('comfirm by Solving the following equation Press OK to continue-')
print(comfirmation)
tm.sleep(1.5)
a=20
b=60
c=100

print('a=20 \nb=60\nc=100')

for Answer in range(3):
    tm.sleep(1.5)
    print('c/a is equal to?:')
    tm.sleep(1.0)
    Answer=int(input('ANS= :'))
    if Answer==5:
        if Answer==5:
           print('Correct!!!\nYou are Verified')
           break
    elif Answer>=6 or Answer<5:
        print('INCORRECT!!! \n Try Again')
else:
 print('Verification Failed!!! \nAttempted 3 Times,Try again later')


tm.sleep(0.4)
print('DEAR ' + name,'Kindly Review Your Information If CORRECT tO PROCEED')
tm.sleep(1.0)
print('Name:',name)
print('Gender:',Gender)
print('Age:',Age)
print('Email:',User_input)
print('Username:',Username)
print('Workhour:',Workhour)
print('password:',password)

tm.sleep(0.5)
print(input('Click ENTER to PROCEED If Details are Correct:'))
tm.sleep(1.5)
print('LOADING..')

tm.sleep(1.0)
print('These may take a while')

tm.sleep(2.7)
print('LAODING.... \nPlease wait While your Information is being processed')
tm.sleep(1.3)
print('These May take a While')
tm.sleep(2.0)
print('CONGRATULATIONS!!! SIGN-UP COMPLETELY SUCCESSFULL')

tm.sleep(0.8)
print(Username,"You're successfully logged in")
tm.sleep(0.4)
print=input('PRESS ENTER:')
tm.sleep(0.8)
print('Click ENTER to continue:')



