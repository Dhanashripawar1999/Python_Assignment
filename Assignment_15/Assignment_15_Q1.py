square = lambda no : no ** 2

def main():

    Data = input("Please Enter A List of Numbers : ")

    #print(Data)
    
    Data = list(map(int , Data.split(",")))
    
    MData = list(map(square, Data))

    print("Required Data : ", MData)


if __name__ == "__main__":
    main()