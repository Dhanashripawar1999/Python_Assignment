def SearchNum(num, search_no):
    #print(num)
    count = 0
    for i in num :
        if i == search_no :

            count = count + 1

    return count        


def main():
    try:

        no=int( input("No  of Elements : ") )

        if  no <= 0 :
            print("Please Enter a positive Number.")
            return
        
    except ValueError:
        print("Please Enter a Valid Integer")

    try:

        Number= list(map(int , input("Please Enter The Numbers : ").split(",")))

        if len(Number)!= no :
           print("Please Enter Exactly", no ," Elements")
           return
        
        Val=int(input("Please enter a Element to Search : "))

        if(len(Val) > 1):
           print("Please Enter only One Number.")
           return
        
    except ValueError:
        print("Please Enter a Valid Input")
        return


    res = SearchNum(Number, Val)

    print("Result is : ", res)

if __name__ == "__main__":
    main()