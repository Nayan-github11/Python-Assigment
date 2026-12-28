# Lambda function hat accept 3 number and retun largest among them 

Large = lambda A,B,C : max(A,B,C)

def main():
    A = int(input("Enter first number : "))
    B = int(input("Enter second number : "))
    C = int(input("Enter third number : "))

    result = Large(A,B,C)

    print(f"Largest number among {A,B,C} is {result}")

if __name__ == "__main__":
    main()