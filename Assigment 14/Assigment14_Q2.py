# Lambda function for cube

Cube = lambda A : A ** 3

def main():
    No = int(input("Enter number : "))

    result = Cube(No)

    print(f"Cube of {No} is {result}")

if __name__ == "__main__":
    main()

