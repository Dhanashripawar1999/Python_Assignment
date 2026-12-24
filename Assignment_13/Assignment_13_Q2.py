def Area(r,pi=3.14):

    result = pi * r * r

    return result

def main():

    radius= float(input("Please Enter Value : "))

    area = Area (radius)

    print("The area of Circle is : ", area)

if __name__ == "__main__":
    main()