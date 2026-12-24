#Write a program which accepts one number and prints reverse of that number.
#Input:123
#Output:321

def reverse_num(Num):
    reverse = 0
    while(Num > 0):
        Answer = Num % 10
        reverse = (reverse * 10) + Answer
        Num = Num //10
    return reverse


def main():
    No = int(input("Enter a number: "))
    print("Given number is ",No)
    Result = reverse_num(No)
    print("Reverse number is ",Result)

if __name__ == "__main__":
    main()

#Output:
# Enter a number: 123
# Given number is  123
# Reverse number is  321
