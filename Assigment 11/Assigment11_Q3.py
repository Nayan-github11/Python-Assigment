def sumDigit(i):
    total = 0

    while i > 0:
        total += i % 10       #extract last digit
        i //= 10             #remove last digit
    return total

def main():
    No = int(input("Enter the number : "))

    result = sumDigit(No)

    print("Sum of digits is : ", result)

if __name__ == "__main__":
    main()