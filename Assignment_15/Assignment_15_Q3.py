Odd = lambda no : no % 2 == 1

def main():

    Data = input("Please Enter A List of Numbers : ")

    #print(Data)
    
    Data = list(map(int , Data.split(",")))
    
    FData = list(filter(Odd, Data))

    if FData == [] :
        print("Given List Does not Contain Any Odd Number")

    else:    
        print("List of Odd Numbers : ", FData) 


if __name__ == "__main__":
    main()