def sub(a,b):
    return a-b

def add(x,y):
    return x-y

name = input("Enter your name: ")
attendance = int(input("Enter your attendance: "))

def eligibility_of_exam(name, attendance):
    if attendance >= 75:
        return True
    elif attendance >= 65:
        return False
    else:
        return "Try next time"

result = eligibility_of_exam(name, attendance)
print(result)





    
    


