# Code with funtion that tells if number is even or odd after accepting the number

def CheckEven(No):
    if No % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")

def main():
    No = int(input("Enter the number : "))

    result = CheckEven(No)

if __name__ == "__main__":
    main()