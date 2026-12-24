def ChkDiv(No):
    if(No % 3 == 0 and No % 5 == 0):
        return True
        
    else:
        return False 

def main():

    No=int(input("Please Enter a Number : "))

    isdivisible=ChkDiv(No)

    if(isdivisible == True):
        print("The Number is Divisible by 3 and 5")

    else :
          print("The Number is Not Divisible by 3 and 5")   


if __name__ == "__main__":
    main()