
Count = lambda no : no % 2 == 0 

def Filter(Task , elements):
    count = 0

    for no in elements:
        res=Task(no)
        if res == True :
            count = count + 1

    return count    


def main():

    Data = input("Please enter the Numbers : ")

    Data = list(map(int , Data.split(",")))

    FData = Filter(Count,Data)

    print("Count of Even Numbers is : ",FData)


if __name__ == "__main__":
    main()