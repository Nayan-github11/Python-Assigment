# Program which accept number from user and display factoral of that number

def factoral(n):
    fact = 1

    for i in range(1, n +1):
        fact = fact * i
    return fact

def main():
    N = int(input("Enter the number : "))

    result = factoral(N)

    print(f"The factoral of {N} is : ", result)

if __name__ == "__main__":
    main()  