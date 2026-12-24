def Area(l,w):

    result = l * w 

    return result

def main():

    length= float(input("Please Enter Length : "))

    width= float(input("Please Enter width : "))

    area = Area (length , width)

    print("The area of Rectangle is : ", area)

if __name__ == "__main__":
    main()