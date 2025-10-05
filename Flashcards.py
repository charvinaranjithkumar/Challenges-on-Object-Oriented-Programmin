class flashcard:
    def __init__(self,word,meaning):
        self.word=word
        self.meaning=meaning
    def __str__(self):
        return self.word+'('+self.meaning+")"
flash=[]
print("Welcome to flashcard application!!")
while(True):
    word=input("Enter the word that you have to add to the flashcard: ")
    meaning=input("Enter the meaning of the word: ")
    flash.append(flashcard(word,meaning))
    option=int(input("Enter 0 if you still want to add words to the flashcard else add 1 to stop it:"))
    if (option):
        break
print("\n Your flashcard:")
for i in flash:
    print("``",i)