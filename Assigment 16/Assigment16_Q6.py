# Program that accepts umber and tell wheather it is Positive, Negative or Zero

def CheckInt(No):
    if No > 0:
        print("Positive Number")
    elif No <0:
        print("Negative Number")
    else:
        print("Zero")

def main():
    No = int(input("Enter the number : "))

    result = CheckInt(No)

if __name__ == "__main__":
    main()