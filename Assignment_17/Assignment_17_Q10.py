def AddDigit(No):

    Sum = 0
    
    while No > 0 :
        digit = No % 10
        
        Sum = Sum + digit
        
        No = No // 10
        
    return Sum    


def main():

    no = int (input("Please Enter a Number : "))

    res= AddDigit(no)

    print("Addition of Total digit : ", res)

if __name__ == "__main__":
    main()