Multiplication = lambda A , B : A * B

def main():
    try:

        number1 = int(input(" Please Enter first Number : "))

        number2 = int(input(" Please Enter second Number : "))

    except ValueError:
        print("Invalid Input! Please Enter a valid integer.")    
        return

    Ans = Multiplication(number1,number2)
    
    print("Multiplication is  : ", Ans)

    
if __name__ == "__main__":
    main()