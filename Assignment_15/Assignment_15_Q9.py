from functools import reduce

Multiplication = lambda  A , B  : A * B 

def main():

    Data = input("Please enter the Numbers : ")

    Data = list(map(int , Data.split(",")))

    RData = reduce(Multiplication,Data)

    print("Product of All Elements in List : ",RData)


if __name__ == "__main__":
    main()