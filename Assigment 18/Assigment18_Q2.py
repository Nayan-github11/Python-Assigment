# Accept N number from user save it in ist and returns maximum value of list 

def Max(Values):
    return max(Values) 

def main():
    Data = []

    size = int(input("Enter the number of elements : "))

    for i in range(size):
        No = int(input())
        Data.append(No)

    result = Max(Data)

    print("Maximum among all elements is : ", result)

if __name__ == "__main__":
    main()