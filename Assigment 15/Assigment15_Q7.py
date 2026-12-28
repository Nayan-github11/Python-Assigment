# lamda fution using map which accept list of string and give list of string having length greater than 5.

maxString = lambda X : len(X) > 5

def main():
    data = ["Toyota", "Skoda", "KIA", "TATA", "BMW", "Mahindra"]

    print("Elements are : ", data)
    
    maxS = list(filter(maxString, data))

    print("Elements with max length is : ", maxS)

if __name__ == "__main__":
    main()
