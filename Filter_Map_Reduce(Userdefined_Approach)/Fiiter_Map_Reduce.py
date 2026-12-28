Check_even= lambda No: (No % 2 == 0)

Increment = lambda No: No + 1

addition = lambda a,b: a+b

def filterX(Task , Elements):
    Result = []
    for No in Elements:
        Ret = Task(No)

        if (Ret == True):
            Result.append(No)
    return Result

def mapX(Task , Elements):
    Result = []
    for No in Elements:
        Ret = Task(No)
        Result.append(Ret)
    return Result


def reduceX(Task, Elements):
    Ret = 0
    for No in Elements:
        Ret = Task(Ret, No)
    return Ret
    
def main():
    Data = [1,2,3,4,5,6,7,8,9]
    print("Input data: ",Data)

    FData = list(filterX(Check_even, Data)) #throwback function..call function from function

    print("Data after filter: ",FData) #2,4,6,8

    MData = list(mapX(Increment,FData))

    print("Data after map: ",MData) #3,5,7,9

    RData = (reduceX(addition, MData))

    print("Data after reduce: ",RData)

if __name__ == "__main__":
    main()

# Input data:  [1, 2, 3, 4, 5, 6, 7, 8, 9]
# Data after filter:  [2, 4, 6, 8]
# Data after map:  [3, 5, 7, 9]
# Data after reduce:  24

