def Function(no):
    res = ""
    while no >=1 :
        res=res + "*"
        no = no - 1

    print(res)


def main():
    No = int(input("Please Enter a number : "))

    Function(No)

if __name__ == "__main__":
    main()        