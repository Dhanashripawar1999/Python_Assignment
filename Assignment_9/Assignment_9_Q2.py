def chkGreater(No1,No2):
    if(No1 > No2):
        result=f"The Greater No is : {No1}"

    else:
        result=f"The Greater No is : {No2}"  

    return result      
 
def main():
    Value1=int(input("Enter First Number : "))

    Value2=int(input("Enter Second Number : "))

    Result=chkGreater(Value1,Value2)

    print(Result)

if __name__ == "__main__":
    main() 