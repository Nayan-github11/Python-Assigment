# Pattern

def displayPatter(n):
    for i in range(n):
        print(" * " * n)    

def main():
    i = int(input("Enter the number : "))

    pattern = displayPatter(i)

    print(pattern)

if __name__ == "__main__":
    main()