from functools import reduce

MIN = lambda A,B : min(A , B)

def main():

    Data = input("Please Enter A List of Numbers : ")
    
    Data = list(map(int , Data.split(",")))
    
    RData = reduce(MIN, Data)
   
    print("Minimum Number in List : ", RData) 


if __name__ == "__main__":
    main()