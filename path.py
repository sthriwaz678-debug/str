class IOString():

    def __init__(self):
        self.str1 = ""
    def get_String(self):
        self.str1 = input("enter string: ")
    def print_string(self):
        print("res is ",self.str1.upper())
ob = IOString()
ob.get_String()
ob.print_string()