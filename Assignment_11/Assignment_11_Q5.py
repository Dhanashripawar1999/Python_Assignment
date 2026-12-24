def ReverseNo(num):

    reverseNo=0
    num= abs(num)

    while num > 0 :
        Digit = num % 10

        reverseNo = (reverseNo*10) + Digit
        
        num = num //10
        
    # print (count)
    return reverseNo
     
def main():

    no1 = int(input("Please Enter a Number  : "))

    no2= ReverseNo(no1)

    if(abs(no1) == no2 ):
        print("It is Palindrome Number")

    else:
         print("It is Not Palindrome Number")    

    #print("Result : ", result)    

if __name__ == "__main__":
    main()