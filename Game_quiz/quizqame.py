#For loops
#Nested loops
#lists, sets and tuples
#Dictionaries
#Random module
#Functions\

#Create a quiz game that
#Randomly selects Qns
#stores qns, options and answer in one place- each qn is a dic inside a list
#tracks score
#prevents qn repetition
#Shows final result


#Hint for functions
#display qn 
#get user answer, compare with real answer and update score.
#Show score
#Start game function

import random

valid_choices = ("A", "B","C", "D")
score = 0
questions_list= [
    {
        "quiz": "Which company makes the Mustang?",
        "options": ("A. Ford", "B. Toyota", "C. BMW", "D. Honda"),
        "answer": "A"
    },
    {
        "quiz": "SUV stands for?",
        "options": ("A. Small Utility Van", "B. Sports Utility Vehicle", "C. Super Urban Vehicle", "D. Speed Utility Van"),
        "answer": "B"
    },
    {
        "quiz": "Most cars run on?",
        "options": ("A. Petrol", "B. Diesel", "C. Water", "D. Hydrogen"),
        "answer": "A"
    },
    {
        "quiz": "Which company makes the Civic?",
        "options": ("A. Honda", "B. Ford", "C. Nissan", "D. Toyota"),
        "answer": "A"
    },
    {
        "quiz": "Logo with 3point star belongs to?",
        "options": ("A. Mercedes-Benz", "B. Audi", "C. BMW", "D. Volkswagen"),
        "answer": "A"
    },
]
#functions
#function to display a qn
def start_game():
    print("-------------🎴🌼WELCOME TO THE GAME🚙🚘---------")
start_game()

def  get_user_answer():
        while True:
            user_guess = str(input("Please select your answer to proceed (A, B, C or D): ")).upper()
            global valid_choices 
            if user_guess == "":
                print("Cannot be blank")
            elif user_guess not in valid_choices:
                print(" Choose answer as either (A, B, C or D)")
            else:
                return user_guess
        
def display_question():
    global score
    for question in questions_list:
        print(question["quiz"])
        for option in question["options"]: 
            print(option)          
        user_guess = get_user_answer() 
        if user_guess == question["answer"]:
            print("CORRECT!")
            score += 1
        else:
            print("INCORRECT!")
            print(f"The answer is {question["answer"]}")

    print("-------------------------🎊🎊🎊🎊🎊🎊🎊🎊-----------------------------------")
    print(f"Your Final score  is: {score}/{len(questions_list)}")

        
    print()
  
display_question()
    



















  
  