def Iteration(Val):
    data=[]
    for i in range(1, Val + 1 ):
       # print(i)
       data.append(i)

    data.reverse()

    return data 

        
def main():    

    No = int(input("Please Enter Number : "))

    res = Iteration(No)

    print(res)


if __name__ == "__main__":
    main()
