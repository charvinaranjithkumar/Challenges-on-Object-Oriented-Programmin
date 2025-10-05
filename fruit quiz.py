import random
class FruitQuiz:
    def __init__(self):
        self.fruits={"apple":"red","banana":"yellow","grapes":"green" ,"orange":"orange" ,"blueberry":"blue" ,"mango":"yellow"  ,"watermelon":"green"}
    def quiz(self):
        while (True):
            fruit,color=random.choice(list(self.fruits.items()))
            print("What is the colour of {}".format(fruit))
            user_answer=input()
            if (user_answer.lower()==color):
                print("Wow!! congratulation you've got it right!!")
            else:
                print("Oh no! bettter luck next time!")
            option=int(input("Enter 0 if you want to continue playing the game!! Else enter 1: "))
            if (option):
                break
print("Welcome to fruit quiz!!")
fq=FruitQuiz()
fq.quiz()