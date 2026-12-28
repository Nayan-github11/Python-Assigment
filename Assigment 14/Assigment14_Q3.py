# Lambda function for maximum number among 2

Max = lambda A, B : max(A,B)

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    result = Max(No1,No2)

    print(f"Greater number between", No1,"&", No2 , "is ", result)

if __name__ == "__main__":
    main()

