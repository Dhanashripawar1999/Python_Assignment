Even = lambda no : no % 2 == 0

def main():

    Data = input("Please Enter A List of Numbers : ")

    #print(Data)
    
    Data = list(map(int , Data.split(",")))
    
    FData = list(filter(Even, Data))

    if FData == [] :
       print("Given List Does not Contain Any Even Number")

    else:   
        print("List of Even Numbers : ", FData) 


if __name__ == "__main__":
    main()