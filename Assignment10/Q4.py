#  Write a program which accepts one number and prints all even numbers till that number.
#  Input : 10
#  Output : 2 4 6 8 10

def Check_even(No):
    List = []
    for i in range(1,No+1):
        if(i % 2 == 0):
           List.append(i)
    return List

def main():
    Num = int(input("Enter a number: "))
    Answer = Check_even(Num)
    print(Answer)

if __name__ == "__main__":
    main()

#  Output:
# Enter a number: 10
# [2, 4, 6, 8, 10]
