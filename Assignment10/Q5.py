#  Write a program which accepts one number and prints all odd numbers till that number.

def Check_odd(No):
    List = []
    for i in range(1,No+1):
        if (i % 2 != 0):
            List.append(i)
        else:
            pass
    return List

def main():
    Num = int(input("Enter a number : "))
    print("The number is : ",Num)
    Answer = Check_odd(Num)
    print("The odd numbers are ",Answer)

if __name__ == "__main__":
    main()

# Output:
# Enter a number : 10
# The number is :  10
# The odd numbers are  [1, 3, 5, 7, 9]
