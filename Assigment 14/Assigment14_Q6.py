# Lambda function that returns true if number is Even

Odd = lambda X : X %2 != 0 

def main():
    No = int(input("Enter number : "))
    
    result = Odd(No)

    print(result)

if __name__ == "__main__":
    main()

