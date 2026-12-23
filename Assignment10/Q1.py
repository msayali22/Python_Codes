# Write a program which accepts one number and prints multiplication table of that number.
# Input : 4
# Output : 4 8 12 16 20 24 28 32 36 40

def Multi_table(Num):
    print("Multiplication table for",Num, "is : ")
    for i in range(1,11):
        print(Num, "*", i, Num*i)
    return 

def main():
    No = int(input("Enter a number: "))
    Multi_table(No)

if __name__ == "__main__":
    main()

# Output:
# Enter a number: 4
# Multiplication table for 4 is : 
# 4 * 1 4
# 4 * 2 8
# 4 * 3 12
# 4 * 4 16
# 4 * 5 20
# 4 * 6 24
# 4 * 7 28
# 4 * 8 32
# 4 * 9 36
# 4 * 10 40
