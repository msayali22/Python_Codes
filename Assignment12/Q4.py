#Write a program which accepts one number and prints that many numbers starting from 1.
# Input : 5
# Output: 1 2 3 4 5

def sequence(Num):
    for i in range(1,Num+1):
        print(i)
    return i

def main():
    No = int(input("Enter a number: "))
    print("Number is: ",No)
    Result = sequence(No)
    

if __name__ == "__main__":
    main()

#Output:
# Enter a number: 5
# Number is:  5
# 1
# 2
# 3
# 4
# 5
