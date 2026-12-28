
ChkLength = lambda no : len(no) > 5 

def main():

    Data = input("Please enter the Values : ")

    Data =Data.split(",")

    FData = list(filter(ChkLength,Data))

    print("Required Result is : ",FData)


if __name__ == "__main__":
    main()