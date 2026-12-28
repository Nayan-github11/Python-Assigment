# lamda funtion using filter which accept list of number and give list of Odd of those numbber

CheckOdd = lambda X : X % 2 != 0

def main():
    data = [1,2,3,4,5,6,7,8,9,10]

    print("Numbers are : ", data)
    
    fdata = list(filter(CheckOdd, data))

    print("List of Odd number is : ", fdata)

if __name__ == "__main__":
    main()
