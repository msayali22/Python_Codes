# Write a program which accepts marks and display grades:
# >=75 = Extinction
# >=60 =First class
# >=50 = Second class
# <50 = Fail

def grade(Marks):
    if (Marks >= 75):
        print("Grade : Distinction")
    elif((Marks >= 60)and(Marks <75)):
        print("Grade : First Class")
    elif ((Marks >=50) and (Marks < 60 )):
        print("Grade : Second Class")
    elif (Marks < 50):
        print("Grade : Fail")
    else:
        print("Invalid")

def main():
    score = int(input("Enter the marks: "))
    grade(score)

if __name__ == "__main__":
    main()

# Output:
# Enter the marks: 89
# Grade : Distinction
