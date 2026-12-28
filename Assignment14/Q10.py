# Write a lambda function which accepts three numbers and returns largest number.

def Largest_Num(N1,N2,N3):
    if ((N1 > N2) and (N1 > N3)):
        print(N1,"Is largest")
    elif ((N2 > N1) and (N2 > N3)):
        print(N2,"Is largest")
    else:
        print(N3,"Is largest")
    return

def main():
    Num1 = int(input("Enter first number: "))
    Num2 = int(input("Enter second number: "))
    Num3 = int(input("Enter third number: "))
    Largest_Num(Num1 ,Num2, Num3)

if __name__ == "__main__":
    main()

# Output
# Enter first number: 34
# Enter second number: 56
# Enter third number: 25
# 56 Is largest
