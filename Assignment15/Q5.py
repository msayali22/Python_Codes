# Write a lambda function using reduce() which accepts a list of numbers and returns a maximum number.

from functools import reduce

def Max_num(Num1, Num2):
    if Num1 > Num2:
        Max_No = Num1
    else:
        Max_No = Num2
    return Max_No

def main():
    Data = []
    N = int(input("Enter range of numbers: "))
    for i in range(0,N):
        print("Enter number: ")
        Val = int(input())
        Data.append(Val)
    print("Data is: ",Data)

    RData = reduce(Max_num , Data)
    print("Maximum number is: ",RData)

if __name__ == "__main__":
    main()

# Output
# Enter range of numbers: 4
# Enter number: 
# 23
# Enter number: 
# 56 
# Enter number: 
# 87
# Enter number: 
# 36
# Data is:  [23, 56, 87, 36]
# Maximum number is:  87
