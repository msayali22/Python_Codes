# Write a program which accepts one number and prints sum of first N natural numbers.
#  Input : 5
#  Output : 15

def Summation(No):
    Sum = 0
    for i in range(1, No+1):
        Sum = Sum + i
    return Sum

def main():
    Num = int(input("Enter a number: "))
    print("The number is ", Num)
    Answer = Summation(Num)
    print("The sum is ",Answer)

if __name__ == "__main__":
    main()

# Output:
# Enter a number: 5
# The number is  5
# The sum is  15
