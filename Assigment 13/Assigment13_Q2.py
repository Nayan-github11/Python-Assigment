#Programm that accepts radius and gives Area of circle

def circle(r, pi = 3.14):
    Area = ((r * r) * pi)
    return Area

def main():
    r = int(input("Enter the radius : "))

    result = circle(r)

    print("Area of Circle is : ", result)

if __name__ == "__main__":
    main()