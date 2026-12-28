# Lambda function that returns true if number is divisible by 5

Add = lambda X, Y : X + Y 

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    
    result = Add(No1, No2)

    print("Addition is :", result)

if __name__ == "__main__":
    main()

