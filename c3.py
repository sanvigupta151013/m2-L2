def cube(number):
    return number**3

number = int(input("enter a number here: "))

def checking(number):
    if number % 3 == 0:
        return cube(number)
    else:
        return None

print(checking(number))   