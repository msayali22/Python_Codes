# Write a lambda function which accepts two numbers and returns maximum numbers

def Max_Num(Num1, Num2):
    if (Num1 > Num2 == 0):
        print(Num1 ,"is Maximum")
    else:
        print(Num2,"is Maximum")
    return

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    Max_Num(No1,No2)

if __name__ == "__main__":
    main()

# Output:
# Enter first number: 15
# Enter second number: 89
# 89 is Maximum
