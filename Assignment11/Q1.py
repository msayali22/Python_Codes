#Write a program which accepts one number and checks whether it is prime or not.
#Input : 11
#Output : Prime number

def is_prime(Num):
    for i in range(2,Num):
        if (Num % i != 0):
            return True
        else:
            return False

def main():
    No = int(input("Enter a number: "))
    print("Given number is: ",No)
    Result = is_prime(No)
    if Result == True:
        print("Number is prime")
    else:
        print("Number is not prime")

if __name__ == "__main__":
    main()


#Output:
# Enter a number: 11
# Given number is:  11
# Number is prime
