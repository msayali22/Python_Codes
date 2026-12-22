# Write a program which accepts one number and prints square of that number.
# Input : 5
# Output: 25

def Square(No):
    Result = 0
    Result = No * No
    return Result

def main():
    Num = int(input("Enter a number: "))
    print("Number is ",Num)
    Answer = Square(Num)
    print("Square is ", Answer)

if __name__ == "__main__":
    main()

#Output
# Enter a number: 5
# Number is  5
# Square is  25
