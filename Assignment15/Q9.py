# Write a lambda function using reduce() which accepts a list of numbers and returns a product of all numbers

from functools import reduce
Product = lambda Num1,Num2 : Num1 * Num2


def main():
    Data = list()
    N = int(input("Enter range of numbers: "))
    for i in range(0,N):
        print("Enter number: ")
        Val = int(input())
        Data.append(Val)
    print("Data is: ",Data)

    RData =reduce(Product , Data)
    print("Product is: ",RData)

if __name__ == "__main__":
    main()


# Output:
# Enter range of numbers: 3
# Enter number: 
# 2
# Enter number: 
# 4
# Enter number: 
# 5
# Data is:  [2, 4, 5]
# Product is:  40
