# Write a program which accepts one number and checks whether it is divisible by 3 and 5
# Input : 15
# Output: Divisible by 3 and 5

def Check_divisibility(Num):
    if ((Num % 3 == 0 ) and (Num % 5 == 0 )):
        return True
    else:
        return False

def main():
    No = int(input("Enter a number: "))
    print("Number is ",No)
    Answer = Check_divisibility(No)

    if Answer == True:
        print(No,"is divisible by 3 and 5")
    else:
        print(No,"is not divisible by 3 and 5")

if __name__ == "__main__":
    main()


#Output
# Enter a number: 15
# Number is  15
# 15 is divisible by 3 and 5
