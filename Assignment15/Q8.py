# Write a lambda function using filter() which accepts list of numbers and returns list of numbers divisible by both 3 and 5.

div_3_5 = lambda Num: ((Num % 3 ==0) and (Num % 5 ==0))

def main():
    Data = list()
    N = int(input("Enter range of numbers: "))
    for i in range(0,N):
        print("Enter number: ")
        Val = int(input())
        Data.append(Val)
    print("Data is: ",Data)

    FData = list(filter(div_3_5 , Data))
    print("Numbers divisible by both 3 and 5 : ",FData)

if __name__ == "__main__":
    main()

# Output:
# Enter range of numbers: 5
# Enter number: 
# 30
# Enter number: 
# 15
# Enter number: 
# 45
# Enter number: 
# 56
# Enter number: 
# 60
# Data is:  [30, 15, 45, 56, 60]
# Numbers divisible by both 3 and 5 :  [30, 15, 45, 60]
