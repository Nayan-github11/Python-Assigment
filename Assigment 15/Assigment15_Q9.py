# lamda fution using map which accept list of number and give list of number divisible by 3 and 5.

from functools import reduce

prod = lambda X,Y : X * Y

def main():
    data = [1,2,3,4,5,6]

    print("Elements are : ", data)
    
    pdata = reduce(prod, data)

    print("Product of elements is : ", pdata)

if __name__ == "__main__":
    main()
