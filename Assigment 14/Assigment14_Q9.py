# Lambda function that returns addition of numbers

Multiply = lambda X, Y : X * Y

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    
    result = Multiply(No1, No2)

    print("Product of two number is :" ,result)

if __name__ == "__main__":
    main()

