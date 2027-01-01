def ChkPrime(no):

    count = 0

    for i in range(1,no +1):
        if  no % i == 0:
            count = count + 1

    if count == 2 :
        print("It is Prime Number")

    else:
        print("It is not Prime Number")            

def main():

    no1 = int (input("Please Enter a Number : "))

    ChkPrime(no1)
         

if __name__ == "__main__":
    main()