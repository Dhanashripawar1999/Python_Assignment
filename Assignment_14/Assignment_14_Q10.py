ChkMax = lambda no1,no2,no3: max(no1,no2,no3)

def main():

    no1=int(input("Please Enter First Number : "))

    no2=int(input("Please Enter Second Number : "))

    no3=int(input("Please Enter Third Number : "))

    res=ChkMax(no1,no2,no3)

    print("The Maximum Number is :  ", res)


if __name__ == "__main__":
    main()
    