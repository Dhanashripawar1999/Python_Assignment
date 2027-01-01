from functools import reduce

filterno = lambda No : No >= 70 and No <= 90 
    
Increment = lambda No : No + 10 

Multiplication = lambda A , B :  A * B

def main():
    try:

        number1 = list(map( int , input(" Please Enter Numbers : ").split(",") ) )

        if len(number1) <= 1 :
            print("A List Should Contain Minimum Two Numbers. ")
            return

    except ValueError:
        print("Invalid Input! Please Enter a valid integer.")   
        print("Enter values like this : ex :-  12, 13 ,14") 
        return

    FData = list(filter( filterno,number1))
    #print("Result   : ", FData)

    if FData == [] :
       print("Given List does not have Number Between 70 to 90")
       return 

    MData = list (map (Increment , FData))
    #print("Result   : ", MData)

    RData = reduce(Multiplication , MData)

    print("Result   : ", RData)

    
if __name__ == "__main__":
    main()