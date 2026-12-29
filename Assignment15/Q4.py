# Write a lambda function using reduce() which accepts a list of numbers and returns a addition of numbers.
from functools import reduce
addition = lambda A , B : A + B

def main():
    Sum = 0
    Data = []
    N = int(input("Enter range of numbers: "))
    for i in range(0,N):
        print("Enter number: ")
        Val = int(input())
        Data.append(Val)
    print("Data is: ",Data)

    RData = reduce(addition, Data)
    print("Final output: ",RData)

if __name__ == "__main__":
    main()

# Output:
# Enter range of numbers: 4
# Enter number: 
# 10
# Enter number: 
# 20
# Enter number: 
# 30
# Enter number: 
# 40
# Data is:  [10, 20, 30, 40]
# Final output:  100
