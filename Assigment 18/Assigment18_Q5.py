# Accept N number from user save it in ist and returns additon of all number from that list 
import MarvellousNum as mn

def addition(Value):
    sum = 0
    for i in Value:
        sum = sum + i
    return sum

def main():
    Data = []

    size = int(input("Enter number of elements : "))

    print("Enter the number : ")
    
    for i in range(size):
        No = int(input())
        Data.append(No)

    print("List = ", Data)

    prime_list = mn.ChkPrime(Data)

    print("Prime Number from list are : ", prime_list)

    Data_2 = addition(prime_list)

    print("Addition of all prime number is : ", Data_2)

if __name__ == "__main__":
    main()

