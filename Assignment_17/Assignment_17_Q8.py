def Display(No):

    count = 1

    while count <= No :

        res =""

        for i in range(1,count + 1 ):

            res= res + str(i) + " "

        print(res)

        count = count + 1
    #print(res)

def main():

    no = int (input("Please Enter a Number : "))

    Display(no)

if __name__ == "__main__":
    main()