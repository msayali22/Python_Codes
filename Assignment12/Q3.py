# Write a program which accepts two numbers and prints addition,substraction,multiplication and division.

def Addition(Num1,Num2):
    return Num1 + Num2

def Substraction(Num1,Num2):
    if Num1 > Num2:
        return Num1 - Num2
    else:
        return Num2 - Num1

def Multiplication(Num1,Num2):
    return Num1 * Num2

def Division(Num1,Num2):
    if Num1 > 0 and Num2 > 0:
        return Num1 / Num2

def main():
    Num1 = int(input("Enter number 1: "))
    Num2 = int(input("Enter number 2: "))
    add = Addition(Num1,Num2)
    sub = Substraction(Num1,Num2)
    mult = Multiplication(Num1,Num2)
    div = Division(Num1,Num2)

    print("Addition is ",add)
    print("Substraction is ",sub)
    print("Multiplication is ",mult)
    print("Division is ",div)

if __name__ == "__main__":
    main()

#Output:
# Enter number 1: 10
# Enter number 2: 20
# Addition is  30
# Substraction is  10
# Multiplication is  200
# Division is  0.5
