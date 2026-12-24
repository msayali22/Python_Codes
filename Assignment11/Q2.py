#Write a program which accepts one number and prints count of digits in that number.
#Input: 7521
#Output: 4

def Count_Num(Num):
    count = 0
    while(Num>0):
        Answer = Num % 10
        count = count + 1
        Num = int(Num / 10)
    return count

def main():
    No = int(input("Enter a number: "))
    print("Given number is: ",No)
    Result= Count_Num(No)
    print("Count of digits: ",Result)

if __name__ =="__main__":
    main()


#Output:
# Enter a number: 7521
# Given number is:  7521
# Count of digits:  4
