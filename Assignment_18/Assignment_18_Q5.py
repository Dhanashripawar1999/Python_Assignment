import MarvellousNum as mn

def ListPrime():
    try:

       no=int( input("No  of Elements : ") )

       if no <= 0 :
           
            print("Please Enter a Positive Number")
            return


    except ValueError:
        print("Invali Input Please enter a valid Integer : for ex. 6")
        return     

    try:
        Number= list(map(int , input("Please Enter The Numbers : ").split(",")))

        if len(Number)!= no :
            print("Please Enter Exactly", no ," Elements")
            return
            

    except ValueError:
        print("Invalid Input ! Please Enter a Number Only.")
        return


    res = mn.ChkPrime(Number)

    print("Addition of All Prime Number from Given List : ", res)

if __name__ == "__main__":

    ListPrime()