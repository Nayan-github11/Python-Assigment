# lamda funtion using reduce which accept list of number and give list of Sum of all numbber

from functools import reduce

Add = lambda X, Y : X + Y

def main():
    data = [1,2,3,4,5,6,7,8,9,10]

    print("Numbers are : ", data)
    
    add = reduce(Add, data)

    print("Addition of numbers in list  : ", add)

if __name__ == "__main__":
    main()
