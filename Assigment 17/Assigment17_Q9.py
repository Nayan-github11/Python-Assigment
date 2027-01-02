#Program that accept number and print number of digit in number

def main():
    No = int(input("Enter the number : "))

    No1 = str(No)

    print(f"Number of digits in {No} is : ", len(No1))

if __name__ == "__main__":
    main()