def Summation(num):
    sum=0

    while num > 0 :
        Digit = num % 10
       
        sum = sum + Digit

        num = num //10
        
    # print (count)
    return sum
     
def main():
    no = int(input("Please Enter a Number  : "))

    result= Summation(no)

    print("Total : ", result)    

if __name__ == "__main__":
    main()