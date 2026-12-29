# Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

check_odd = lambda Num : (Num % 2 != 0)

def main():
    Data = []
    N = int(input("Enter range of numbers: "))
    for i in range(0,N):
        print("Enter number: ")
        Val = int(input())
        Data.append(Val)
    print(Data)

    FData = list(filter(check_odd , Data))

    print("Odd numbers are: ",FData)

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
# Odd numbers are:  [1,3,5,7]
