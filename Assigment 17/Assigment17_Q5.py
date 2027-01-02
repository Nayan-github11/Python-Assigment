# Progrm that accepts number from user and print wheather number is prime or not

def isPrime(n):
    if n <= 1:
        return False

    for i in range(2,n):
        if n % i == 0:
            return False

    return True

def main():
    N = int(input("Enter the number : "))

    result = isPrime(N)

    if result == True:
        print("Number is Prime")
    else:
        print("Number is not Prime")

if __name__ == "__main__":
    main()