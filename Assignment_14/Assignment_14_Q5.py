ChkEven = lambda no1: no1 % 2 == 0

def main():

    no1=int(input("Please Enter Number : "))

    res=ChkEven(no1)

    if res==True:
        print("The Number is Even ")

    else:
         print("The Number is Odd ")   


if __name__ == "__main__":
    main()
    