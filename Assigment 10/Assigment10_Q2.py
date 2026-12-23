def table(No):
    Sum = 0
    for i in range(1, No + 1):
        Sum =  (Sum + i)
    return Sum

def main():
    No = int(input("Enter Number : "))
    result = table(No)

    print("Sum of : ", No, " number is ", result)

if __name__ == "__main__":
    main()