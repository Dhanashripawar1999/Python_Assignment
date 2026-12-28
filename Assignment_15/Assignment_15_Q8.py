
ChkDiv = lambda no : no % 3 == 0 and no % 5 == 0 

def main():

    Data = input("Please enter the Numbers : ")

    Data = list(map(int , Data.split(",")))

    FData = list(filter(ChkDiv,Data))

    if FData == [] :
        print("None of the Given Number is divisible by both 3 and 5 ")
    else :
        print("Required Result is : ",FData)


if __name__ == "__main__":
    main()