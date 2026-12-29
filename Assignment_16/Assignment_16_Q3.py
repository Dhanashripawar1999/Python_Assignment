def Add(No1 , No2):
    sum = 0
    sum = No1 + No2
    return sum  


def main():
    no1 = int(input("Please Enter First Number : "))

    no2 = int(input("Please Enter Second Number : "))

    ans = Add(no1 , no2)

    print("Addition is : ", ans)

if __name__ == "__main__":
    main()        