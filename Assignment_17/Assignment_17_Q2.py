def Pattern(No):
    res=""
    count=No

    while count >= 1:
        res = "* " * No
        print(res)
        count = count - 1


def main():

    no1 = int (input("Please Enter a Number : "))

    Pattern(no1)
         

if __name__ == "__main__":
    main()