def reverse(i):
    i = abs(i)

    s = str(i)

    rev = s[::-1]

    return int(rev)

def main():
    No = int(input("Enter the Number: "))

    result = reverse(No)

    print("Reverse of the Number is : ", result)

if __name__ == "__main__":
    main()