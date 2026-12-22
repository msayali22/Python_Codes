# Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.
# Input: 10 20
# Output: 20 is greater.

def ChkGreater(No1,No2):
    if No1 > No2:
        return True   
    else:
        return False

def main():
    Val1 = int(input("Enter Number1: "))
    Val2 = int(input("Enter Number2: "))
    print("Numbers are ",Val1, "and",Val2)
    Answer = ChkGreater(Val1,Val2)
    if Answer == True:
         print(Val1,"Is Greater")
    else:
        print(Val2,"Is Greater")

if __name__ =="__main__":
    main()

#Output:
# Enter Number1: 10
# Enter Number2: 20
# Numbers are  10 and 20
# 20 Is Greater
