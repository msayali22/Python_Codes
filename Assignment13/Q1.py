# Write a program which accepts length and width of rectangle and prints area.

def area(length,width):
    return length * width

def main():
    l = int(input("Enter length of rectangle: "))
    w = int(input("Enter width of rectangle: "))
    Result = area(l,w)
    print("Area of rectangle is :",Result)

if __name__ =="__main__":
    main()

# Output:
# Enter length of rectangle: 7
# Enter width of rectangle: 4
# Area of rectangle is : 28
