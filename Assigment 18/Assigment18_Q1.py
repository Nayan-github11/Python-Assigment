# Accept N number from user save it in ist and returns addition of list 

def Add(Values):
    Sum = 0

    for X in Values:
        Sum = Sum + X

    return Sum

def main():
    Data = []

    size = int(input("Enter the number of elements : "))

    for i in range(size):
        No = int(input())
        Data.append(No)

    result = Add(Data)

    print("Addition of all elements is : ", result)

if __name__ == "__main__":
    main()