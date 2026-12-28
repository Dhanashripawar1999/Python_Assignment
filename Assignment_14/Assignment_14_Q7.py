ChkDiv = lambda no1: no1 % 5 == 0

def main():

    no1=int(input("Please Enter Number : "))

    res=ChkDiv(no1)

    if res==True:
        print("The Number is Divisible by 5 ")

    else:
         print("The Number is Not Divisible by 5 ")   


if __name__ == "__main__":
    main()
    