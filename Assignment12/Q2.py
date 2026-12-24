#Write a program which accepts one number and prints its factors.
#Input: 12
#Output: 1 2 3 4 6 12

def factors(Num):
    List =[]
    for i in range(1,Num+1):
        if (Num % i == 0):
            List.append(i)
    return List

def main():
    No = int(input("Enter a number: "))
    print("Entered number is ",No)
    Result = factors(No)
    print("Factors of given numbers are: ",Result)

if __name__ == "__main__":
    main()

# Output:
# Enter a number: 12
# Entered number is  12
# Factors of given numbers are:  [1, 2, 3, 4, 6, 12]
