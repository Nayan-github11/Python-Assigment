def factorial(No):
    Fact = 1
    for i in range(1, No + 1):
        Fact =   i
    return Fact

def main():
    No = int(input("Enter Number : "))
    result = factorial(No)

    print("Factorial of : ", No, " number is ", result)

if __name__ == "__main__":
    main()