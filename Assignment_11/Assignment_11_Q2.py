def CountDigits(num):
    count=0

    num= abs(num)        # for negative no.

    if num == 0 :
        return 1
    
    while num > 0 :
        num= num //10
        count = count + 1
        
   # print (count)
    return count
     
def main():
    no = int(input("Please Enter a Number  : "))

    result= CountDigits(no)

    print("Total Digits : ", result)    

if __name__ == "__main__":
    main()