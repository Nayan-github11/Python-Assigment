#Program which accepts number and prints its factor

def factor(x):
    factors = []
    for i in range(1, x + 1):
        if(x % i == 0):
            factors.append(i)
    return factors

def main():
    No = int(input("Enter the number : "))

    result = factor(No)

    print("Factor of ", No, " are ", result)

if __name__ == "__main__":
    main()