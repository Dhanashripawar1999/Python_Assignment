def Mimimum(num):
    #print(num)
    Min = num[0]
    
    for no in num:
    
        if no < Min:
            
            Min = no
    
    return Min    


def main():
    no=int( input("No  of Elements : ") )
    
    Number= list(map( int , input("Please Enter The Numbers : ").split(",")))

    if len(Number)!= no :
        print("Please Enter Exactly", no ," Elements")
        return
    

    res = Mimimum(Number)

    print("Mimimum Number is : ", res)

if __name__ == "__main__":
    main()