def Addition(No1,No2):
    result=0
    result = No1 + No2
    return result

def Subtraction(No1,No2):
    result=0
    result = No1 - No2
    return result

def Multiplication(No1,No2):
    result=0
    result = No1 * No2
    return result

def Division(No1,No2):
    result=0
    result = No1 / No2
    return result

def main():

    no1=int(input("Please Enter a First Number : "))

    no2=int(input("Please Enter a Second Number : "))

    Ans = Addition(no1,no2)
    print("The Addition is : " , Ans)

    Ans = Subtraction(no1,no2)
    print("The Subtraction is : " , Ans)

    Ans = Multiplication(no1,no2)
    print("The Multiplication is : " , Ans)

    Ans = Division(no1,no2)
    print("The Division is : " , Ans)

   

if __name__ == "__main__":
    main()