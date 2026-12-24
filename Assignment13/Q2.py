# Write a program which accepts radius of circle and prints area of circle.
pi=3.14
def area(radius):
    return pi * radius * radius

def main():
    r = int(input("Enter radius of circle:"))
    print("Radius of circle is: ",r)
    Result = area(r)
    print("Area of circle is: ",Result)

if __name__ == "__main__":
    main()

# Output:
# Enter radius of circle:5
# Radius of circle is:  5
# Area of circle is:  78.5
