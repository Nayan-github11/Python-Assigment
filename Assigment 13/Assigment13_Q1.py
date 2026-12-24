def rect(a,b):
    Area = (a * b)
    return Area

def main():
    l = int(input("Enter the length : "))
    w = int(input("Enter the width : "))

    result = rect(l,w)

    print("Area of rectangle is : ", result)

if __name__ == "__main__":
    main()