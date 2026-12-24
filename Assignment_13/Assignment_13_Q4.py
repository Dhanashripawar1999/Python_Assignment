def Binary(No):
    binaryno=0
    place=1
    while No > 0:
        digit=  No % 2 
        binaryno = binaryno + (digit * place )
        No = No // 2
        place = place * 10

    return binaryno    

        
def main():

   no = int(input("Please Enter a Number : ")) 

   res = Binary(no)

   print("Binary Equivalent : ",res)
       
    

if __name__ == "__main__":
    main()