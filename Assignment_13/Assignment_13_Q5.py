def Result(m):
    str=""

    if(m >= 75):
        str = "Distinction"

    elif(m>=60):
        str = "First Class"

    elif(m >= 50):
        str = "Second Class"

    else:
        str = "Fail"        

    return str

def main():
    marks= float(input("Please  Enter Marks : "))

    res = Result(marks)   

    print(res)

    
if __name__ == "__main__":
    main()