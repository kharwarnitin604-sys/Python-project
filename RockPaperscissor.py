"""
Workflow in Projeect 
1. Input from user (Rock , papper , Scissor)
2. Input from Computer (Computer will choose ramndoly not Conditonally )
3. Result print

Cases 1 :- Rock 
Rock - Rock = Tie
Rock - Papper = papper Win
Rock - Scissor = Rock Win

Case 2 :- Papper
Papper - Papper = Tie
Papper - Rock = Papper win
Papper - Scissor = Scissor Win

Casr 3 :- Scissor
SCissor - SCissor = Tie
Scissor - Papper = Scissor Win
Scissor - Stone = Stone Win

"""
import random 
item_list = ["Rock","Paper","Scissor"]

user_choice = input("Enter Your move = Rock,paper,Scissor = ")
comp_choice = random.choice(item_list)

print(f"user_choice= {user_choice}, computer_choice = {comp_choice}")

if user_choice == comp_choice :
    print ("Both choice are same: = Match tie ")

elif user_choice == "Rock" :
  if comp_choice == "paper" :  
    print ("Paper cover rock = Computer Win")
  else:
    print("Rock crush the Scissor = You Win")  

    if user_choice == comp_choice :
        print ("Both choice are same = Match Tie ")
    elif user_choice == "Paper":    
           if comp_choice == " Scissor":
               print (" Scissor cut the paper = Computer Win")      
           else:
             print ("Paper Cover the rock = User Win")

    
    if user_choice == comp_choice :
           print("Both choice are same = Match tie")
    elif user_choice == "Scissor":
        if comp_choice =="Rock":
          print ("Rock crush the scissor = Computer Win")
        else :
          print ("Scissor cut the paper = User Win")