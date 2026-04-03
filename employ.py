class Employee:
    def __init__(self):
        print("Employee created")
        def __del__(self):
            print("distroyer called")

def Createobj():
    print("careting obj") 
    obj = Employee()
    print("functionvend")
    return obj

print("calling create function")  
obj= Createobj()
print("program end")