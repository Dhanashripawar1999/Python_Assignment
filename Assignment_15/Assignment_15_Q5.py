from functools import reduce

MAX = lambda A,B : max(A , B)

def main():

    Data = input("Please Enter A List of Numbers : ")
    
    Data = list(map(int , Data.split(",")))
    
    RData = reduce(MAX, Data)
   
    print("Maximum Number in List : ", RData) 


if __name__ == "__main__":
    main()