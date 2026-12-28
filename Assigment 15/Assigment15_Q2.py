# lamda funtion using filter which accept list of number and give list of Even of those numbber

CheckEven = lambda X : X % 2 == 0

def main():
    data = [10,22,45,34,66,7,2,4]

    print("Numbers are : ", data)
    
    fdata = list(filter(CheckEven, data))

    print("List of Even number is : ", fdata)

if __name__ == "__main__":
    main()
