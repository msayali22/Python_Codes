# Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

squares = lambda Num: Num * Num

def main():
    Data = list()
    N = int(input("Enter the range of numbers: "))
    for i in range(0,N):
        print("Enter number: ")
        Val = int(input())
        Data.append(Val)
    print(Data)

    MData = list(map(squares, Data))
    print("List after map: ", MData)

if __name__ == "__main__":
    main()

# Output:
# Enter the range of numbers: 5
# Enter number: 
# 8
# Enter number: 
# 9
# Enter number: 
# 10
# Enter number: 
# 11
# Enter number: 
# 12
# [8, 9, 10, 11, 12]
# List after map:  [64, 81, 100, 121, 144]
