def Addition(num):
    #print(num)
    Sum = 0
    
    for no in num:
    
        #print(no)
        Sum = Sum + int(no)
    
    return Sum    


def main():
    no=int( input("No  of Elements : ") )

    Number= list(input("Please Enter The Numbers : ").split(","))

    if len(Number)!= no:
        print("Please Enter Exactly" , no , "Elements" )
        return

    res = Addition(Number)

    print("Addition is : ", res)

if __name__ == "__main__":
    main()