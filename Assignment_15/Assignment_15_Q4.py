from functools import reduce

Add = lambda A,B : A + B

def main():

    Data = input("Please Enter A List of Numbers : ")
    
    Data = list(map(int , Data.split(",")))
    
    RData = reduce(Add, Data)
   
    print("Addition of All Numbers in List : ", RData) 


if __name__ == "__main__":
    main()