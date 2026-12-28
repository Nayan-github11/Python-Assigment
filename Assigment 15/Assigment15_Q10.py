# lamda fution using filter which accept list of number and give list of number divisible by 3 and 5.

CountEven = lambda X : X % 2 == 0

def main():
    data = [1,2,3,4,5,6]

    print("Elements are : ", data)
    
    adata = list(filter(CountEven, data))

    print("Even numbers are : ", adata)

    bdata = len(adata)

    print("Count of Even numbers are : ", bdata)

if __name__ == "__main__":
    main()
