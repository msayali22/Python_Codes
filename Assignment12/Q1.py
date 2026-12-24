#Write a program which accepts one character and checks whether it is vowel or consonant.
#Input : a
#Output : Vowel

def check_char(Char):
    List=['a','e','i','o','u','A','E','I','O']
    for i in List:
        if (i == Char):
           return True
        else:
            return False

def main():
    word = input("Enter a character: ")
    print("Entered Character is ",word)
    Result = check_char(word)
    if Result == True:
        print("Character is Vowel")
    else:
        print("Character is Consonant")

if __name__ == "__main__":
    main()


#Output:
# Enter a character: a
# Entered Character is  a
# Character is Vowel
