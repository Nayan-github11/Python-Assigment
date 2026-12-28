# Lambda function for square

Sqr = lambda A : A * A

def main():
    No = int(input("Enter number : "))

    result = Sqr(No)

    print(f"Square of {No} is {result}")

if __name__ == "__main__":
    main()