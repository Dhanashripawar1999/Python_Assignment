def CountDigit(No):

    count = 0

    while No > 0 :
        No = No // 10
        count = count + 1
        
    return count    


def main():

    no = int (input("Please Enter a Number : "))

    res= CountDigit(no)

    print("Total digit : ", res)

if __name__ == "__main__":
    main()