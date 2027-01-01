def Factorial(no):
    fact = 1

    while no >= 1 :

        fact = fact * no 

        no = no - 1

    print("Factorial is : ",fact)    



def main():

    no1 = int (input("Please Enter a Number : "))

    Factorial(no1)
         

if __name__ == "__main__":
    main()