def Maximum(num):
    #print(num)
    Max = num[0]
    
    for no in num:
    
        if no >Max:

            Max= no
    
    return Max    


def main():
    no=int( input("No  of Elements : ") )
    
    Number= list(map(int , input("Please Enter The Numbers : ").split(",")))

    if len(Number)!= no :
        print("Please Enter Exactly", no ," Elements")
        return
    

    res = Maximum(Number)

    print("Maximum Number is : ", res)

if __name__ == "__main__":
    main()