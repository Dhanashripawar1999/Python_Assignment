def Table(No):
    Data=list()

    for i in range(1,11,1):

        mupl = No * i

        Data.append(mupl)

    # print(Data)
    return Data


def main():
    No = int(input("Please Enter a Number : "))

    result = Table(No)

    print(result)
 

if __name__ == "__main__":
    main()