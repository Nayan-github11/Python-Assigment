def reverse(i):
    i = abs(i)

    s = str(i)

    rev = s[::-1]
    nrev = int(rev)

    return nrev



def main():
    No = int(input("Enter the Number: "))

    result = reverse(No)

    print(No, result)

    if(No == result):                   #if given number is same as reverse 
        print("Number is Palindromic")
    else:
        print("Number is not Palindromic")


if __name__ == "__main__":
    main()