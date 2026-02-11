import math

def find_square_root(num):
    if num < 0:
        return "Error: Squareroot of negative number is not a real number"
    else:
        return math.sqrt(num)
    
num = float(input("Enter a number: "))
print("Square root:", find_square_root(num))