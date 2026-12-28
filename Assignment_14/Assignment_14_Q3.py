Max = lambda no1,no2 :  no1 if no1 > no2 else no2

def main():

    no1=int(input("Please Enter First Number : "))

    no2=int(input("Please Enter Second Number : "))

    res=Max(no1,no2)

    print("The Maximum Number is : ", res)


if __name__ == "__main__":
    main()
    