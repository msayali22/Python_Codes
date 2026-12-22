# Write a program which accepts one numberand prints cube of that number.

def Cube(No):
    Result = 0
    Result = No * No * No
    return Result

def main():
    Num = int(input("Enter a number: "))
    print("The Number is :",Num)
    Answer = Cube(Num)
    print("Cube is: ",Answer)

if __name__ == "__main__":
    main()

# Output:
# Enter a number: 5
# The Number is : 5
# Cube is:  125
