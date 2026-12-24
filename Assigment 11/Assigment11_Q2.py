def countDigits(i):
    i = abs(i)          #converts negative digit to positive

    s = str(i)          #typecast int to string

    return len(s)       # returns the length of string (count of digit)

def main():
    No = int(input("Enter thr Number : "))

    result = countDigits(No)

    print("No of Digit in ", No, " are ", result)

if __name__ == "__main__":
    main()
