def ChkPrime(num):
    
    PrimeNo = []
    Add = 0

    for no in num:
        
        count = 0

        for i in range(1,no+1):
            if no % i == 0:
                count = count + 1
                #print(count)

        if count == 2 :
             
            PrimeNo.append(no)   

    #print(PrimeNo)    

    for j in PrimeNo:

        Add = Add + j

    #print(Add)
    return Add    

    


