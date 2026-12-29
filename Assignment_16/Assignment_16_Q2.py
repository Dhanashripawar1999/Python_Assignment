def chkNum(No):
    if No % 2 == 0 :
        print("Even Number")
    else:
        print("Odd Number")    


def main():
    no = int(input("Please Enter a Number : "))

    chkNum(no)

if __name__ == "__main__":
    main()        