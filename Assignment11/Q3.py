#Write a program which accepts one number and prints sum of digits.
#Input : 123
# Output : 6

def summation(Num):
    Sum = 0
    while(Num > 0):
        Answer = Num % 10
        Sum = Sum + Answer
        Num = Num // 10
    return Sum

def main():
    No = int(input("Enter a number : "))
    print("Given number is ",No)
    Result = summation(No)
    print("Sum of digits: ",Result)

if __name__ == "__main__":
    main() 

#Output:
# Enter a number : 123
# Given number is  123
# Sum of digits:  6
