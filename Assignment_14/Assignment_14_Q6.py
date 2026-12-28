ChkOdd = lambda no1: no1 % 2 != 0

def main():

    no1=int(input("Please Enter Number : "))

    res=ChkOdd(no1)

    if res==True:
        print("The Number is Odd ")

    else:
         print("The Number is Even ")   


if __name__ == "__main__":
    main()
    