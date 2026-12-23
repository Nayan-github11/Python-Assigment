def Divisible(a):
    if ((a % 3 == 0) and (a % 5 == 0)):
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")

def main():
    No = float(input("Enter the Number : "))

    return Divisible(No)

if __name__ == "__main__":
    main()