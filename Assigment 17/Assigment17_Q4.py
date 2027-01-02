# Program which accept number from user and display addition of factoral of that number

def fact_add(n):
    sum = 0

    for i in range(1,n):
        if n % i ==0:
            sum = sum + i

    return sum

def main():
    N = int(input("Enter the number : "))

    result = fact_add(N)

    print(f"The addition of factoral of {N} is : ", result)

if __name__ == "__main__":
    main()  