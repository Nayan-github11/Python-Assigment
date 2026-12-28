# lamda function using map which accept list of number and give list of square of those numbber

sqr = lambda X : X * X

def main():
    data = [2,3,4]

    print("Numbers in list are : ", data)
    
    sdata = list(map(sqr, data))

    print("Square of numbers are : ", sdata)

if __name__ == "__main__":
    main()
