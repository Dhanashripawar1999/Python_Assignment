def Summation(value):
    sum=0

    for i in range(1,value + 1):
        sum = sum + i

    #print(sum)  
    return sum  

def main():
    No = int(input("Please Enter a Number : "))

    result = Summation(No)

    print(result)
 

if __name__ == "__main__":
    main()