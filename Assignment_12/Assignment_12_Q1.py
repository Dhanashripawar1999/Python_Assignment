def IsVowel(chr):

    if chr.lower in ('a','e','i','o','u'):
        return True

    else:
        return False
    

def main():

    char=input("Please Enter a Character : ")

    res=IsVowel(char)
    if len(char) != 1:
        print("Please Enter Valid Alphabet")

    elif(res == True):

       print("It is a Vowel")

    else:
        print("It is a Consonant")   

if __name__ == "__main__":
    main()