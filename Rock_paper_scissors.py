from tkinter import *
import random

root = Tk()
Title = Label(root,text="Rock paper Scissors", font=("Arial",30,"bold"),bg="cyan",padx=20,pady=20)
opions = Label(root,text="Options:",font=("Arial",10,"bold"))
Outcome = Label(root,text="Outcome:",font=("Arial",10,"bold"))
computer_choices = Label(root)
User_choices = Label(root)


stuff = ["Rock","paper","scissors"]

def choose_button(User_choice):
    print(User_choice)
    Computer_choice = random.choice(stuff)
    result = ("")
    if User_choice == Computer_choice:
        result = "Draw"
    elif (User_choice == "Rock" and Computer_choice == "scissors") or \
    (User_choice == "paper" and Computer_choice == "Rock") or \
    (User_choice == "scissors" and Computer_choice == "paper"):
        result = "You won!"
    else:
        result = "You lost! Skill issue"
    computer_choices.config(text="Computer Choice: "+Computer_choice)
    User_choices.config(text="User choice: "+User_choice)
    Outcome.config(text=result)
        





Rock = Button(root,text="Rock",font=("Arial",12,"bold"),bg="red",command=lambda:choose_button("Rock"))
paper = Button(root,text="Paper",font=("Arial",12,"bold"),bg="green",command=lambda:choose_button("paper"))
scissors = Button(root,text="Scissors",font=("Arial",12,"bold"),bg="blue",command=lambda:choose_button("scissors"))




Title.pack(pady=20)
opions.pack()
Rock.pack()
paper.pack()
scissors.pack()
User_choices.pack()
computer_choices.pack()
Outcome.pack()
root.mainloop()