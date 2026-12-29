# Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.

check_even = lambda Num : (Num % 2 == 0)

def main():
    Data = []
    N = int(input("Enter range of numbers: "))
    for i in range(0,N):
        print("Enter number: ")
        Val = int(input())
        Data.append(Val)
    print(Data)

    FData = list(filter(check_even , Data))

    print("Even numbers are: ",FData)

if __name__ == "__main__":
    main()

# Output:
# Enter range of numbers: 8
# Enter number: 
# 1
# Enter number: 
# 2
# Enter number: 
# 3
# Enter number: 
# 4
# Enter number: 
# 5
# Enter number: 
# 6
# Enter number: 
# 7
# Enter number: 
# 8
# [1, 2, 3, 4, 5, 6, 7, 8]
# Even numbers are:  [2, 4, 6, 8]
