# Write a lambda function using filter() which accepts list of strings and returns list of strings having length greater than 5.

def check_str(str_list):
    New_Data = []
    if len(str_list) > 5:
        New_Data.append(str_list)
    return New_Data

def main():
    Data = list()
    N = int(input("Enter range of numbers: "))
    for i in range(0,N):
        print("Enter string: ")
        Val = input()
        Data.append(Val)
    print("Data is: ",Data)
    RData = list(filter(check_str, Data))
    print("list of string having more than 5 length is: ",RData)
    
if __name__ == "__main__":
    main()

# Output:

# Enter range of numbers: 5
# Enter string: 
# hii
# Enter string: 
# hello
# Enter string: 
# bye
# Enter string: 
# sayali
# Enter string: 
# Marvellous
# Data is:  ['hii', 'hello', 'bye', 'sayali', 'Marvellous']
# list of string having more than 5 length is:  ['sayali', 'Marvellous']
