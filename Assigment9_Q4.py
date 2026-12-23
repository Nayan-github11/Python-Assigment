#Function name as ChkGreater, accpt 2 number and print the gretaer number among them 

def cube(i):
    return (i * i * i)

def main():
    No = int(input("Enter number : "))

    result = cube(No)

    print("Cube of Number is : ", result)

if __name__ == "__main__":
    main()

