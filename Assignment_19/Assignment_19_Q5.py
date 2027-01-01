from functools import reduce

def ChkPrime (no):
    count = 0

    for i in range(1,no + 1 ):
        if no % i == 0:
            count=count + 1

    if count == 2 :
        return no        
    
def Multiply(no) :
    return no * 2

def MaxNo(no1,no2):
    if no1 > no2 :
        return no1
    else:
        return no2       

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

    FData = list(filter( ChkPrime,number1))
    #print("Result   : ", FData)

    if FData == [] :
       print("Given List does not have Number Between 70 to 90")
       return 

    MData = list (map (Multiply , FData))
    #print("Result   : ", MData)

    RData = reduce(MaxNo , MData)

    print("Result   : ", RData)

    
if __name__ == "__main__":
    main()