#Program that accept number and print addition of digit in number

def sumDigit(n):
    sum = 0

    while n > 0:
        digit = n % 10
        sum = sum + digit
        n  = n // 10

    return sum

def main():
    N = int(input("Enter the digit : "))
    result = sumDigit(N)

    print(f"Addition of digits of {N} is :", result)

if __name__ == "__main__":
    main()