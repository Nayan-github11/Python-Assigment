# Lambda function for minimum number among 2 

Min = lambda A, B : min(A, B)

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    result = Min(No1,No2)

    print(f"Smaller number between", No1,"&", No2 , "is", result)

if __name__ == "__main__":
    main()

