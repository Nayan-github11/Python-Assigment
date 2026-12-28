# lamda funtion using reduce which accept list of number and give minimum elements from those numbber

from functools import reduce

Max = lambda X, Y : min(X ,Y)

def main():
    data = [-1,-5,-6,-7,-8,-9]

    print("Numbers are : ", data)
    
    min = reduce(Max, data)

    print("Minimum elements  : ", min)

if __name__ == "__main__":
    main()
