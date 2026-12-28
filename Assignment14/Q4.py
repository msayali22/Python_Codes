# Write a lambda function which accepts two numbers and returns minimum number.

def Min_num(Num1, Num2):
    if Num1 < Num2:
        print(Num1 ,"is minimum")
    else:
        print(Num2,"is minimum")
    return

def main():
    No1 = int(input("Enter number1: "))
    No2 = int(input("Enter number2: "))
    Min_num(No1,No2)

if __name__ == "__main__":
    main()

# Output:
# Enter number1: 45
# Enter number2: 23
# 23 is minimum
