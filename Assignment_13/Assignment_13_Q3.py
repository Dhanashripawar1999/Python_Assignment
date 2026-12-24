def IsPerfect(no):

    no= abs(no)
    sum=0

    for i in range(1,no):
        if no % i == 0 :
            sum = sum + i

    if sum == no :
        # print("1")
        return True
    
    else :
       #  print("2")
        return False        


def main():

    No= int(input("Please Enter Number : "))

    res = IsPerfect (No)

    if (res==True) :
        print("It is Perfect Number")

    else:
        print("It is Not Perfect Number")    
       
    

if __name__ == "__main__":
    main()