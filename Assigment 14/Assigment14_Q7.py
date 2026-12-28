# Lambda function that returns true if number is divisible by 5

ChekDiv = lambda X : X % 5 == 0 

def main():
    No = int(input("Enter number : "))
    
    result = ChekDiv(No)

    print(result)

if __name__ == "__main__":
    main()

