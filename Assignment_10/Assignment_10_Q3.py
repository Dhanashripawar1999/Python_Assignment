def Factorial(value):
    fact=1

    for i in range(1,value +1 ):
        fact=fact * i

   # print (fact)

    return fact  

def main():
    No = int(input("Please Enter a Number : "))

    result = Factorial(No)

    print(result)
 

if __name__ == "__main__":
    main()  