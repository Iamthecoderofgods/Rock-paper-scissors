from tkinter import *
import random

root = Tk()
Title = Label(root,text="Rock paper Scissors", font=("Arial",30,"bold"),bg="cyan",padx=20,pady=20)
opions = Label(root,text="Options:",font=("Arial",10,"bold"))
Outcome = Label(root,text="Outcome:",font=("Arial",10,"bold"))

stuff = ["Rock","paper""scissors"]

def choose_button(User_choice):
    Computer_choice = random.choice(stuff)
    result = ("")
    if User_choice == Computer_choice:
        result = 
    if User_choice  





Rock = Button(root,text="Rock",font=("Arial",12,"bold"),bg="red",command=choose_button("Rock"))
paper = Button(root,text="Paper",font=("Arial",12,"bold"),bg="green",command=choose_button)
scissors = Button(root,text="Scissors",font=("Arial",12,"bold"),bg="blue",command=choose_button)




Title.pack(pady=20)
opions.pack()
Rock.pack()
paper.pack()
scissors.pack()
Outcome.pack()
root.mainloop()