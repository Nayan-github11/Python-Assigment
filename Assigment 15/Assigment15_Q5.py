# lamda fution using map which accept list of number and give maximum elements from those numbber

from functools import reduce

Max = lambda X, Y : max(X ,Y)

def main():
    data = [1,2,3,4,5,6,7,8,9]

    print("Numbers are : ", data)
    
    max = reduce(Max, data)

    print("Maximum elements  : ", max)

if __name__ == "__main__":
    main()
