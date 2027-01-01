def Display(No):
    count = No
    res=""
    for i in range(1, No +1):
        res = res + str(i) + " "

    #print(res)

    while count >= 1 :
        print(res)
        count = count - 1


def main():

    no = int (input("Please Enter a Number : "))

    Display(no)
         
if __name__ == "__main__":
    main()