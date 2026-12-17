#create class
class iostring():

    #constructor to set default value
    def __init__(self):
        self.str1 = ""

    #function to get input from user
    def get_string(self):
        self.str1 = input("enter string :")

    #function to print the string in upper case
    def print_upper(self):
        print("result is :", self.str1.upper())

#object creation
str1 = iostring()

#call functions
str1.get_string()  
str1.print_string()
7