# Write aprogram which accepts one number and prints factorial of that number.
#  Input : 5
#  Output : 120

def Factorial(Num):
    fact = 1
    for i in range(1,Num+1):
        fact = fact * i
    return fact

def main():
    No = int(input("Enter a number: "))
    Answer = Factorial(No)
    print("The factorial is: ",Answer)

if __name__ == "__main__":
    main()

# Output:
# Enter a number: 5
# The factorial is:  120
