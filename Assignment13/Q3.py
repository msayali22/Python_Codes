# Write a program which accepts one number and checks whether it is perfect number or not.
# Input: 6
# Output: Perfect number

def perfect(Num):
    Sum = 0
    for i in range(1,Num):
        if (Num % i == 0):
            Sum =Sum + i
    return Sum

def main():
    No = int(input("Enter a number: "))
    Result = perfect(No)
    if Result == No:
        print("Number is perfect number.")
    else:
        print("Number is not perfect number.")

if __name__ == "__main__":
    main()

# Output: 
# Enter a number: 6
# Number is perfect number.
