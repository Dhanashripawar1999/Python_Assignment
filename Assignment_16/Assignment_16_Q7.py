def CheckDiv(no):

    if no % 5 == 0 :
        print("True")

    else:
        print("False")        


def main():
    No = int(input("Please Enter a number : "))

    CheckDiv(No)

if __name__ == "__main__":
    main()        