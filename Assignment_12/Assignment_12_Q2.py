def Factor(val):
    Fdata=[]

    for i in range(1,val + 1 ):

        if  val % i == 0 :
            Fdata.append(i)

    # print(Fdata)
    return Fdata        


def main():

    no=int(input("Please Enter a Number : "))

    result = Factor(no)

    print(result) 

if __name__ == "__main__":
    main()