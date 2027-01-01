square = lambda A : A ** 2

def main():
    try:

        number = int(input(" Please Enter a Number : "))

        Ans = square(number)

        print("Result : ", Ans)

    except ValueError:
        print("Invalid Input! Please Enter a valid integer.")    

if __name__ == "__main__":
    main()