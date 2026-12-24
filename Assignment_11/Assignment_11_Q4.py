def ReverseNo(num):

    reverseNo=0

    while num > 0 :
        Digit = num % 10

        reverseNo = (reverseNo*10) + Digit
        
        num = num //10
        
    # print (count)
    return reverseNo
     
def main():
    no = int(input("Please Enter a Number  : "))

    result= ReverseNo(no)

    print("Result : ", result)    

if __name__ == "__main__":
    main()