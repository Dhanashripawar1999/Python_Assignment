def Length(val):
    
    i = 0
    count = 0

    while i < len(val):
        count = count + 1
        i = i + 1

    print(count)     


def main():
    str = input ("Please Enter a Value : ")
    
    Length(str)

if __name__ == "__main__":
    main()        