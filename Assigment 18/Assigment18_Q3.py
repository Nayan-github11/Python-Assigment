# Accept N number from user save it in ist and returns maximum value of list 

def Min(Values):
    return min(Values) 

def main():
    Data = []

    size = int(input("Enter the number of elements : "))

    for i in range(size):
        No = int(input())
        Data.append(No)

    result = Min(Data)

    print("Minimum among all elements is : ", result)

if __name__ == "__main__":
    main()