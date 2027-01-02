#Display pattern

def pattern(n):
    for i in  range(n,0,-1):
        print(" * " * i)

def main():
    N = int(input("Enter the number : "))

    result = pattern(N)

if __name__ == "__main__":
    main()