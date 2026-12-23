#Function name as ChkGreater, accpt 2 number and print the gretaer number among them 

def sqr(i):
    return (i * i)

def main():
    No = int(input("Enter number : "))

    result = sqr(No)

    print("Square of Number is : ", result)

if __name__ == "__main__":
    main()

