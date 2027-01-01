def AddFactor(no):
    sum = 0

    for i in range(1,no + 1 ,1):
        if  no % i == 0:
            sum = sum + i

    print("Addition of All Factor of Given Number is : ",sum)    


def main():

    no1 = int (input("Please Enter a Number : "))

    AddFactor(no1)
         

if __name__ == "__main__":
    main()