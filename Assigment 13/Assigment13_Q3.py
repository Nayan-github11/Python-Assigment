#Programm that accepts number and tell whether is it perfect number or not

def isPerfect(n):
    sum = 0
    for i in range(1,n):
        if n % i == 0:
            sum += i
    return sum == n


def main():
    No = int(input("Enter the number : "))

    if (isPerfect(No)):
        print("It is Perfect Number")
    else:
        print("It is not Perfect Number")

if __name__ == "__main__":
    main()