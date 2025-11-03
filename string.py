class IOstring:
    def __init__(self):
        self.str1 = ""
    def string(self):
        self.str1 = input("Please enter a word: ")
    def upper(self):
        print("The string is now:",self.str1.upper())

object = IOstring()
object.string()
object.upper()

class words:
    def __init__(self):
        self.length = ""
    def player(self):
        self.length = input("Enter a word: ")
    def len(self):
        print("The length of the word is:",len(self.length))
letter = words()
letter.player()
letter.len()