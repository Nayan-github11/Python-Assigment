# Accept N number from user save it in ist and returns frequency pf specific value of list 

def main():
    Data = []

    size = int(input("Enter the number of elements : "))

    print("Enter the elements : ")

    for i in range(size):
        No = int(input())
        Data.append(No)

    print("Data : ", Data)

    countVlaue = int(input("Enter the number whose frequency you wish to count : "))

    count = 0

    for i in Data:
        if i == countVlaue:
            count = count + 1 

    print(f"Frequency of {countVlaue} is {count}")

if __name__ == "__main__":
    main()
