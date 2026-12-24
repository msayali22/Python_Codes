#write a program which accepts one number and checks whether it is palindrome or not.
#Input: 121
# Output: Palindrome

def check_palindrome(Num):
    reverse = 0
    while (Num > 0):
        Answer = Num % 10
        reverse = (reverse * 10) + Answer
        Num = Num // 10
    return reverse

def main():
    No = int(input("Enter a number: "))
    print("Given number is ", No)
    Result = check_palindrome(No)
    if No == Result:
        print("Number is palindrome.")
    else:
        print("Number is not palindrome.")

if __name__ == "__main__":
    main()

# Output:
# Enter a number: 121
# Given number is  121
# Number is palindrome.
