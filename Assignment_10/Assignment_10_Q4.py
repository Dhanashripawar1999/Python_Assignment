def chkeven(value):

    Elist=[]

    for i in range(1,value + 1):

        if (i % 2 == 0):
            Elist.append(i)
            #return True

    return Elist   


def main():

    no= int(input("Please Enter a Number : "))

    result=chkeven(no)

    print(result)


if __name__ == "__main__":
    main()