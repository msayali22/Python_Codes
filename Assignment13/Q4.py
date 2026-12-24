# Write a program which accepts one number and prints binary equivalent.

def Binary(Num):
    Answer = 0
    count = 1
    while(Num > 0):
        Digit = Num % 2
        Answer = Answer + (Digit * count)
        count = count * 10
        Num = Num // 2
    return Answer

def main():
    No = int(input("Enter a number: "))
    Result = Binary(No)
    print("Binary equivalent:", Result)

if __name__ == "__main__":
    main()

# Output: 
# Enter a number: 12
# Binary equivalent: 1100
