# Write a program which accepts one number and prints that many numbers in reverse order.
# Input: 5
# Output: 5 4 3 2 1

def rev_sequence(Num):
    for i in range(Num,0,-1):
        print(i)
    return

def main():
    No = int(input("Enter a number: "))
    print("Number is ",No)
    Result= rev_sequence(No)

if __name__ == "__main__":
    main()

# Output:
# Enter a number: 5
# Number is  5
# 5
# 4
# 3
# 2
# 1
