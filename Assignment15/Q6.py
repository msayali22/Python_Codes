# Write a lambda function using reduce() which accepts a list of numbers and returns a minimum number.
from functools import reduce
def Min_Num (Num1,Num2):
    if Num1 < Num2:
        Min_No = Num1
    else:
        Min_No = Num2
    return Min_No

def main():
    Data = list()
    N = int(input("Enter range of numbers: "))
    for i in range(0,N):
        print("Enter number: ")
        Val = int(input())
        Data.append(Val)
    print("Data is: ",Data)

    RData = reduce(Min_Num, Data)
    print("Minimum number is: ",RData)

if __name__ == "__main__":
    main()


# Output:
# Enter range of numbers: 4
# Enter number: 
# 34
# Enter number: 
# 87
# Enter number: 
# 56
# Enter number: 
# 29
# Data is:  [34, 87, 56, 29]
# Minimum number is:  29
