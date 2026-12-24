def chkPrime(num):
    count=0

    for i in range(1,num +1 ):
        if num % i == 0 :
            count = count + 1

    if count == 2:
        return True

    else:
        return False
     
def main():
    no = int(input("Please Enter a Number  : "))

    Isprime= chkPrime(no)

    if(Isprime == True):
        print("It is Prime Number")

    else:
        print("It is Not Prime Number")    

if __name__ == "__main__":
    main()