
import Arithmetic

def main():

    no1 = int (input("Please Enter First Number : "))

    no2 = int (input("Please Enter Second Number : "))

    Ans = Arithmetic.Add(no1 , no2)
    print("Addition is : " , Ans)

    Ans = Arithmetic.Sub(no1 , no2)
    print("Subtraction is : " , Ans)

    Ans = Arithmetic.Mult(no1 , no2)
    print("Multiplication is : " , Ans)

    Ans = Arithmetic.Div(no1 , no2)
    print("Division is : " , Ans)            

if __name__ == "__main__":
    main()