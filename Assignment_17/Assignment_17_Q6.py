def Display(No):

    str =""

    while No >= 1 :
        str = " * " * No

        print(str)

        No = No - 1


def main():

    no = int (input("Please Enter a Number : "))

    Display(no)
         

if __name__ == "__main__":
    main()