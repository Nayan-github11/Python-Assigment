#Display pattern

def patter(n):
    for row in range(n):
        for col in range(1, n + 1):
            print(col, end=" ")

        print()

def main():
    N = int(input("Enter the number : "))

    result = patter(N)

if __name__ == "__main__":
    main()