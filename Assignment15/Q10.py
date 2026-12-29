# Write a lambda function using filter() which accepts list of numbers and returns count of even numbers

def Even_count(Num):
    Count = 0
    if Num % 2 == 0:
        Count = Count + 1
    return Count

def main():
    Data = list()
    N = int(input("Enter range of numbers: "))
    for i in range(0,N):
        print("Enter number: ")
        Val = int(input())
        Data.append(Val)
    print("Data is: ",Data)

    FData = list(filter(Even_count , Data))
    print("Count is : ",len(FData))
    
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
# Data is:  [1, 2, 3, 4, 5, 6, 7, 8]
# Count is :  4
