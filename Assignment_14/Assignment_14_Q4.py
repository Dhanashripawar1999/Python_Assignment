Min = lambda no1,no2 : no1 > no2

def main():

    no1=int(input("Please Enter First Number : "))

    no2=int(input("Please Enter Second Number : "))

    res=Min(no1,no2)

    if res==True:
        print("The Minimun Number is : ",no2)

    else:
         print("The Minimum Number is : ",no1)   

    


if __name__ == "__main__":
    main()
    